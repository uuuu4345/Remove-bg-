from flask import Flask, request, send_file
from flask_cors import CORS
from rembg import remove
import io

app = Flask(__name__)
CORS(app)

@app.route("/remove-bg", methods=["POST"])
def remove_bg_api():
    if 'image' not in request.files:
        return "No image found", 400
    file = request.files['image']
    result = remove(file.read())
    return send_file(io.BytesIO(result), mimetype='image/png')