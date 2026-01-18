# QR Code Generator 🔗

A simple FastAPI-based QR Code Generator that converts **text or URLs** into QR codes.

## 🚀 Features
- Generate QR codes for text or URLs
- Instant QR rendering
- Lightweight & fast
- Deployable on **Vercel**

## 🛠 Tech Stack
- **FastAPI**
- **Python**
- **qrcode (PIL)**
- **Vercel Serverless Functions**

## 📁 Project Structure
```
qr-generator/
├── main.py
├── requirements.txt
├── vercel.json
└── README.md
```

## ▶ Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open in browser:
```
http://127.0.0.1:8000
```

## ☁ Deploy to Vercel

1. Push this repository to **GitHub**
2. Go to **https://vercel.com**
3. Click **New Project**
4. Import the repository
5. Framework preset: **Other**
6. Click **Deploy** 🚀

## 📦 Requirements

```
fastapi
qrcode[pil]
python-multipart
```

## ✨ Future Enhancements
- Download QR button
- Custom QR colors & sizes
- Logo inside QR
- AJAX-based generation (no page reload)
- Mobile-first UI

---
Made with ❤️ using FastAPI
