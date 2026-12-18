import qrcode


# размер картинки
qr = qrcode.QRCode(
    version = 1,
    box_size = 5,
)

qr.add_data('https://www.youtube.com/watch?v=GtKm6ylFNOg')

img = qr.make_image(fill_color="black", back_color="white")
img.save(r".\\pictures\\link_to_lesson_3.png")
