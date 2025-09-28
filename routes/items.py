from flask import Blueprint, request, jsonify
import os

items_bp = Blueprint('items', __name__)

@items_bp.route('/', methods=['POST'])
def create_item():
    # Extract form data
    title = request.form.get('title')
    description = request.form.get('description')
    status = request.form.get('status')
    image = request.files.get('image')

    # Debug logs
    print("🔔 Route triggered")
    print("Form data:", request.form)
    print("File data:", request.files)

    # Validate required fields
    if not title or not description or not status:
        return jsonify({'message': 'Missing required fields'}), 400

    # Handle image upload
    image_url = None
    if image and image.filename != '':
        upload_folder = 'static/uploads'
        os.makedirs(upload_folder, exist_ok=True)
        image_path = os.path.join(upload_folder, image.filename)
        image.save(image_path)
        image_url = f'/{image_path}'

    # Simulate saving to database
    item_data = {
        'title': title,
        'description': description,
        'status': status,
        'image_url': image_url
    }

    # Return success response
    return jsonify({
        'message': 'Item submitted successfully!',
        'item': item_data
    }), 200
