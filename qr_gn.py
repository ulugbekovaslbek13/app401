# Ishga tushirishdan oldin terminalda: pip install qrcode pillow
import qrcode

# QR kod ichiga yashirinadigan ma'lumot
data = "https://github.com" 

print("⏳ QR kod yaratilmoqda...")
qr = qrcode.QRCode(version=1, box_size=10, border=5)
qr.add_data(data)
qr.make(fit=True)

# Rasmni saqlash
img = qr.make_image(fill_color="black", back_color="white")
img.save("my_github_qr.png")

print("✅ QR kod muvaffaqiyatli saqlandi! (my_github_qr.png)")