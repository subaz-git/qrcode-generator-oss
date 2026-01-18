from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, StreamingResponse
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image, ImageDraw
import io

app = FastAPI()


# ---------- QR STYLE FUNCTION ----------
def generate_styled_qr(data: str) -> Image.Image:
    qr = qrcode.QRCode(
        version=2,
        error_correction=ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    draw = ImageDraw.Draw(img)

    size = img.size[0]
    red = "#ef4444"

    # 🔴 Highlight inner squares of finder patterns
    finder_positions = [
        (40, 40),
        (size - 110, 40),
        (40, size - 110),
    ]

    for x, y in finder_positions:
        draw.rectangle([x+30, y+30, x+60, y+60], fill=red)

    # 🔴 Corner brackets
    def corner(x, y, dx, dy):
        draw.line([(x, y), (x + dx, y)], fill=red, width=6)
        draw.line([(x, y), (x, y + dy)], fill=red, width=6)

    pad = 15
    length = 40

    corner(pad, pad, length, length)
    corner(size - pad, pad, -length, length)
    corner(pad, size - pad, length, -length)
    corner(size - pad, size - pad, -length, -length)

    return img


# ---------- UI ----------
@app.get("/", response_class=HTMLResponse)
async def home():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>QR Generator</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">

<style>
body {
    margin: 0;
    height: 100vh;
    background: #020617;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: Inter, sans-serif;
}

.card {
    background: rgba(15,23,42,0.8);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.08);
    padding: 32px;
    border-radius: 18px;
    width: 100%;
    max-width: 420px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.6);
    color: #e5e7eb;
}

h1 {
    text-align: center;
    margin-bottom: 8px;
}

p {
    text-align: center;
    color: #94a3b8;
    margin-bottom: 20px;
}

input {
    width: 100%;
    padding: 14px;
    border-radius: 10px;
    border: 1px solid #334155;
    background: #020617;
    color: white;
    outline: none;
}

button {
    margin-top: 16px;
    width: 100%;
    padding: 14px;
    border-radius: 12px;
    border: none;
    cursor: pointer;
    font-weight: 600;
    background: linear-gradient(135deg, #ef4444, #f97316);
    color: white;
    font-size: 16px;
}

button:hover {
    opacity: 0.9;
}
</style>
</head>

<body>
<div class="card">
    <h1>QR Code Generator</h1>
    <p>Create stylish, scannable QR codes</p>

    <form action="/generate" method="post">
        <input name="data" placeholder="Enter text or URL" required />
        <button type="submit">Generate QR</button>
    </form>
</div>
</body>
</html>
"""


# ---------- QR ENDPOINT ----------
@app.post("/generate")
async def generate(data: str = Form(...)):
    img = generate_styled_qr(data)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)

    return StreamingResponse(buf, media_type="image/png")
