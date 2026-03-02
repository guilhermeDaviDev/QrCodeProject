import qrcode

# Conteúdo do QR Code
data = "https://github.com/guilhermeDaviDev"

# Cria o QR
qr = qrcode.QRCode(
    version=None,  # automático
    error_correction=qrcode.constants.ERROR_CORRECT_Q,
    box_size=10,
    border=4,
)

qr.add_data(data)
qr.make(fit=True)

# Gera imagem
img = qr.make_image(fill_color="black", back_color="white")

# Salva arquivo
img.save("qrcode1.png")

print("QR Code gerado com sucesso!")