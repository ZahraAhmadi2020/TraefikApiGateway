from flask import Flask, Response, request
import qrcode
from io import BytesIO

app = Flask(__name__)


# QR code is my linkdin address .
@app.route('/status')
def status():
    return {"status": "OK", "service": "QR Code Generator"}

@app.route('/generate')
def generate_qr():
    text = request.args.get('text', '')
    if not text:
        return {"error": "Text parameter is required"}, 400
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill='black', back_color='white')
    img_io = BytesIO()
    img.save(img_io, 'PNG')
    img_io.seek(0)
    return Response(img_io.getvalue(), mimetype='image/png')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)