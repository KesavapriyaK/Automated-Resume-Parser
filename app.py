from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from resume_parser import parse_resume
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        file = request.files["resume"]

        if file and file.filename.endswith(".pdf"):
            filename = secure_filename(file.filename)
            path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(path)

            result = parse_resume(path)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
