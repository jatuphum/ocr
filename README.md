# PDF to Text Converter with Typhoon OCR 1.5

เว็บแอปพลิเคชันสำหรับแปลงไฟล์ PDF เป็น Text โดยใช้ Typhoon OCR 1.5 API

## ✨ Features

- 📄 แปลง PDF เป็น Text ด้วย Typhoon OCR 1.5
- 🎨 UI ที่ทันสมัยและใช้งานง่าย
- 📱 Responsive Design รองรับทุกขนาดหน้าจอ
- 🖱️ รองรับ Drag & Drop
- 📋 คัดลอกข้อความทั้งหมดได้
- 💾 ดาวน์โหลดผลลัพธ์เป็นไฟล์ TXT
- 🔄 แสดงผลแยกตามหน้า PDF

## 🚀 การติดตั้ง

### ข้อกำหนดระบบ

- Python 3.8 หรือใหม่กว่า
- poppler-utils (สำหรับแปลง PDF เป็นรูปภาพ)

### 1. ติดตั้ง poppler-utils

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install -y poppler-utils
```

**macOS:**
```bash
brew install poppler
```

**Windows:**
ดาวน์โหลดจาก https://github.com/oschwartz10612/poppler-windows/releases/

### 2. ติดตั้ง Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. ตั้งค่า Environment Variables

สร้างไฟล์ `.env` จาก template:

```bash
cp .env.example .env
```

แก้ไขไฟล์ `.env` และใส่ API Key ของคุณ:

```env
TYPHOON_API_KEY=your_actual_api_key_here
TYPHOON_API_URL=https://api.opentyphoon.ai/v1/vision/ocr
```

**หมายเหตุ:** หากไม่มี API Key แอปจะแสดงข้อความแจ้งเตือนแทนผลลัพธ์ OCR

## 📖 การใช้งาน

### เริ่มต้นเซิร์ฟเวอร์

```bash
python app.py
```

หรือ

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### เปิดใช้งานในเว็บเบราว์เซอร์

เปิดเบราว์เซอร์และไปที่:
```
http://localhost:8000
```

### วิธีการใช้งาน

1. คลิกที่พื้นที่อัพโหลดหรือลาก PDF มาวาง
2. เลือกไฟล์ PDF ที่ต้องการแปลง (ขนาดไม่เกิน 10 MB)
3. คลิกปุ่ม "แปลงเป็น Text"
4. รอผลลัพธ์ (อาจใช้เวลาสักครู่ขึ้นอยู่กับจำนวนหน้า)
5. ดูผลลัพธ์ที่แบ่งตามหน้า PDF
6. คัดลอกข้อความหรือดาวน์โหลดเป็นไฟล์ TXT

## 🛠️ API Endpoints

### `GET /`
แสดงหน้าเว็บหลัก

### `POST /api/convert`
แปลง PDF เป็น Text

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: file (PDF file)

**Response:**
```json
{
  "success": true,
  "filename": "example.pdf",
  "total_pages": 3,
  "results": [
    {
      "page": 1,
      "text": "ข้อความจากหน้า 1..."
    },
    {
      "page": 2,
      "text": "ข้อความจากหน้า 2..."
    }
  ]
}
```

### `GET /api/health`
ตรวจสอบสถานะของเซิร์ฟเวอร์

**Response:**
```json
{
  "status": "healthy",
  "api_configured": true
}
```

## 📁 โครงสร้างโปรเจค

```
ocr/
├── app.py              # Backend API (FastAPI)
├── index.html          # Frontend UI
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
├── .gitignore         # Git ignore rules
└── README.md          # เอกสารนี้
```

## 🎨 Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **pdf2image** - แปลง PDF เป็นรูปภาพ
- **Pillow** - จัดการรูปภาพ
- **requests** - เรียกใช้ Typhoon OCR API
- **python-dotenv** - จัดการ environment variables

### Frontend
- **HTML5** - โครงสร้างหน้าเว็บ
- **CSS3** - การออกแบบและ animations
- **Vanilla JavaScript** - ฟังก์ชันการทำงาน
- **Fetch API** - เชื่อมต่อกับ Backend

## 🔒 ความปลอดภัย

- ไฟล์ที่อัพโหลดจะถูกประมวลผลในหน่วยความจำ ไม่บันทึกลงดิสก์
- รองรับเฉพาะไฟล์ PDF เท่านั้น
- จำกัดขนาดไฟล์ไม่เกิน 10 MB
- API Key ถูกเก็บใน environment variables

## ⚠️ หมายเหตุ

- ความแม่นยำของการแปลงขึ้นอยู่กับคุณภาพของ PDF และ Typhoon OCR 1.5 API
- สำหรับ PDF ที่มีหลายหน้า อาจใช้เวลาในการประมวลผล
- ตรวจสอบให้แน่ใจว่ามี poppler-utils ติดตั้งอยู่ในระบบ

## 📝 License

MIT License

## 👨‍💻 Author

Created for PDF to Text conversion using Typhoon OCR 1.5
