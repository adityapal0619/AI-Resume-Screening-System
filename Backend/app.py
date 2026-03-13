import sys
import os

# Add parent folder to path so Python can find model folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, request, jsonify
from model.resume_model import analyze_resume

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# create uploads folder automatically
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return "AI Resume Screening System Running"


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["resume"]

    path = os.path.join(UPLOAD_FOLDER, file.filename)

    file.save(path)

    score = analyze_resume(path)

    return jsonify({"score": score})


if __name__ == "__main__":
    app.run(debug=True)