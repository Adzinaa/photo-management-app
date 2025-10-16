from flask import render_template, redirect, url_for, flash, request, session
from werkzeug.utils import secure_filename
from app import app
from app.forms import LoginForm, UploadForm
import os

CATEGORIES = [('category1', 'Category 1'), ('category2', 'Category 2')]

def get_home_images():
    upload_folder = os.path.join(app.static_folder, 'photos')
    images = [f for f in os.listdir(upload_folder) if os.path.isfile(os.path.join(upload_folder, f))]
    return images

def get_uploaded_images():
    upload_folder = os.path.join(app.static_folder, 'uploads')
    images = []
    for category_dir in os.listdir(upload_folder):
        category_path = os.path.join(upload_folder, category_dir)
        if os.path.isdir(category_path):
            images.extend([os.path.join(category_dir, f) for f in os.listdir(category_path) if os.path.isfile(os.path.join(category_path, f))])
    return images


session = {
    "authenticated": 0,
}

ALLOWED_USERS = {
    "test": "test123"
}

@app.route('/')
def index():
    home_images = get_home_images()
    uploaded_images = get_uploaded_images() if session.get('authenticated') else []
    return render_template('index.html', home_images=home_images, uploaded_images=uploaded_images, authenticated=session.get('authenticated', 0))

@app.route("/login", methods=["GET", "POST"])
def login():
    error_msg = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username in ALLOWED_USERS and ALLOWED_USERS[username] == password:
            session['authenticated'] = 1
            session['username'] = username
            flash('You run as administrator, now you can upload photos')
            return redirect("/upload")
        else:
            error_msg = "Invalid username or password"
    return render_template("login.html", error_msg=error_msg, session=session)

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    form = UploadForm()
    if form.validate_on_submit():
        file = form.file.data
        filename = secure_filename(file.filename)
        if form.title.data:
            filename = secure_filename(form.title.data) + os.path.splitext(filename)[1]
        category = form.category.data
        upload_folder = os.path.join(app.static_folder, 'uploads', category)
        os.makedirs(upload_folder, exist_ok=True)
        file.save(os.path.join(upload_folder, filename))
        flash('Image successfully uploaded and displayed')
        return redirect(url_for('upload'))
    return render_template('upload.html', form=form, session=session)

@app.route('/about')
def about():
    return render_template("about.html", authenticated=session.get('authenticated', False))
