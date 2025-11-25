import qrcode

# The data you want inside the QR
data = "https://obsoletekulture.co.za"

# Create QR object
qr = qrcode.QRCode(
    version=1,            # size of the QR (1–40)
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,          # size of each square
    border=4,             # thickness of border
)

qr.add_data(data)
qr.make(fit=True)

# Create the image
img = qr.make_image(fill_color="black", back_color="white")

# Save it
img.save("my_qr_code.png")

print("QR Code saved as my_qr_code.png")
