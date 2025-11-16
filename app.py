import os
import base64
import io
from typing import Optional
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pdf2image import convert_from_bytes
import requests
from dotenv import load_dotenv
import aiofiles

# Load environment variables
load_dotenv()

app = FastAPI(title="PDF to Text Converter with Typhoon OCR 1.5")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration
TYPHOON_API_KEY = os.getenv("TYPHOON_API_KEY", "")
TYPHOON_API_URL = os.getenv("TYPHOON_API_URL", "https://api.opentyphoon.ai/v1/vision/ocr")
UPLOAD_DIR = "uploads"

# Create upload directory if it doesn't exist
os.makedirs(UPLOAD_DIR, exist_ok=True)


def convert_pdf_to_images(pdf_bytes: bytes) -> list:
    """Convert PDF to images"""
    try:
        images = convert_from_bytes(pdf_bytes, dpi=300)
        return images
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error converting PDF: {str(e)}")


def image_to_base64(image) -> str:
    """Convert PIL Image to base64 string"""
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return img_str


async def ocr_with_typhoon(image_base64: str) -> str:
    """Perform OCR using Typhoon OCR 1.5 API"""
    if not TYPHOON_API_KEY:
        # Fallback: simple text extraction without OCR
        return "[OCR API Key not configured - Please set TYPHOON_API_KEY in .env file]"

    try:
        headers = {
            "Authorization": f"Bearer {TYPHOON_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "typhoon-v1.5-ocr",
            "image": image_base64,
            "prompt": "Extract all text from this image. Preserve the layout and formatting as much as possible."
        }

        response = requests.post(TYPHOON_API_URL, json=payload, headers=headers, timeout=30)

        if response.status_code == 200:
            result = response.json()
            return result.get("text", result.get("content", ""))
        else:
            return f"[OCR Error: {response.status_code} - {response.text}]"

    except Exception as e:
        return f"[OCR Exception: {str(e)}]"


@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the main HTML page"""
    try:
        async with aiofiles.open("index.html", mode="r", encoding="utf-8") as f:
            content = await f.read()
        return HTMLResponse(content=content)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Error: index.html not found</h1>", status_code=404)


@app.post("/api/convert")
async def convert_pdf(file: UploadFile = File(...)):
    """Convert PDF to text using Typhoon OCR"""

    # Validate file type
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    try:
        # Read PDF file
        pdf_bytes = await file.read()

        # Convert PDF to images
        images = convert_pdf_to_images(pdf_bytes)

        # Process each page
        results = []
        for idx, image in enumerate(images):
            page_num = idx + 1

            # Convert image to base64
            image_base64 = image_to_base64(image)

            # Perform OCR
            text = await ocr_with_typhoon(image_base64)

            results.append({
                "page": page_num,
                "text": text
            })

        return JSONResponse(content={
            "success": True,
            "filename": file.filename,
            "total_pages": len(images),
            "results": results
        })

    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "api_configured": bool(TYPHOON_API_KEY)
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
