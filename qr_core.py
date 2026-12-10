import qrcode


def make_qr(text):
    qr = qrcode.QRCode(
        box_size=10,
        border=4
    )

    qr.add_data(text)
    qr.make(fit=True)

    return qr.make_image(
        fill_color="#0B2A5B",
        back_color="white"
    )