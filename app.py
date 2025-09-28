from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = os.path.join(app.static_folder, 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/items/', methods=['POST'])
def upload_item():
    title = request.form.get('title')
    description = request.form.get('description')
    status = request.form.get('status')
    image = request.files.get('image')

    if not (title and description and status and image and allowed_file(image.filename)):
        return jsonify({'message': 'Invalid submission. Please fill all fields and upload a valid image.'}), 400

    filename = secure_filename(image.filename)
    image.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    # Here you could save item details to a database if needed

    return jsonify({'message': 'Item submitted successfully!'})

@app.route('/images/')
def images():
    images = [f for f in os.listdir(app.config['UPLOAD_FOLDER'])
              if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
    print("Found images:", images)  # Debug print
    return render_template('images.html', images=images)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    claimed_image = request.args.get('image') if request.method == 'GET' else request.form.get('claimed_image')
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        claimed_image = request.form.get('claimed_image')
        print(f"Contact message from {name} ({email}): {message}")
        if claimed_image:
            print(f"Claimed image: {claimed_image}")
        return render_template('contact.html', success=True, claimed_image=claimed_image)
    return render_template('contact.html', success=False, claimed_image=claimed_image)

if __name__ == '__main__':
    app.run(debug=True)