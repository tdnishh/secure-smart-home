import qrcode

url = "https://secure-smart-home-q03z.onrender.com/login"

img = qrcode.make(url)

img.save("login_qr.png")

print("QR Generated")