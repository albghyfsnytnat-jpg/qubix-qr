from flask import Flask, render_template, request
from qr_core import make_qr
import io
import base64

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    qr = None

    if request.method == "POST":
        text = request.form.get("text", "").strip()

        if text:
            image = make_qr(text)
            buffer = io.BytesIO()
            image.save(buffer, format="PNG")
            qr = base64.b64encode(buffer.getvalue()).decode()

    return render_template("index.html", qr=qr)


if __name__ == "__main__":
    app.run(debug=True)