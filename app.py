#!/usr/bin/env python3
"""
AI Virtual Try-On App
Femirins (https://github.com/femirins)

Features:
- Upload user photo and clothing item
- AI superimposes clothing onto user
- Preview and download result
"""

import os
from flask import Flask, app, render_template, request, redirect, url_for, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg'}

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_files():
    if 'user_photo' not in request.files or 'clothing_item' not in request.files:
        return redirect(request.url)

    user_photo = request.files['user_photo']
    clothing_item = request.files['clothing_item']

    if user_photo.filename == '' or clothing_item.filename == '' or not allowed_file(user_photo.filename) or not allowed_file(clothing_item.filename):
        return redirect(request.url)

    # Save files
    user_filename = secure_filename(user_photo.filename)
    clothing_filename = secure_filename(clothing_item.filename)
    user_path = os.path.join(app.config['UPLOAD_FOLDER'], user_filename)
    clothing_path = os.path.join(app.config['UPLOAD_FOLDER'], clothing_filename)
    user_photo.save(user_path)
    clothing_item.save(clothing_path)

    # Call mock AI to process images
    from app.process import mock_tryon
    result_path = os.path.join(app.config['UPLOAD_FOLDER'], "result.jpg")
    mock_tryon(user_path, clothing_path, result_path)
    result_image = "result.jpg"

    return render_template('result.html', result_image=result_image, user_image=user_filename, clothing_image=clothing_filename)


@app.route('/static/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)