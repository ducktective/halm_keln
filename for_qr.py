import qrcode


# размер картинки
qr = qrcode.QRCode(
    version = 1,
    box_size = 5,
)

qr.add_data('https://www.youtube.com/watch?v=zc12_pfjjZc')

img = qr.make_image(fill_color="black", back_color="white")
img.save(r".\\pictures\\link_to_lesson_2.png")
