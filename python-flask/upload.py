import os
from flask import Blueprint,current_app, render_template, request, flash,redirect

upload_bp = Blueprint("upload", __name__)

ALLOWED_EXT = {"png","jpg", "jpeg", "pdf", "csv"}

def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXT

@upload_bp.route("/upload", methods=["POST", "GET"])
def upload_file():
    if request.method == "POST":
        file = request.files["file"]
        print(file)

        if file.filename == "":
            flash("No file selected", "error")
            return redirect(request.url)
        
        if not allowed_file(file.filename):
            flash("File type not allowed", "error")
            return redirect(request.url)
        
        print(current_app.config['UPLOAD_FOLDER'])
        print(os.path.join(current_app.config['UPLOAD_FOLDER'],file.filename))
        file.save(os.path.join(current_app.config['UPLOAD_FOLDER'],file.filename))
        return "File Upload Successfully"
    
    return render_template("upload.html")