import os
from flask import request, jsonify, current_app
from werkzeug.utils import secure_filename
from database.db_config import db_session
from database.schema import Agent

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def update_image(agent_id):
    """
    API to update the image for a specific agent.
    Removes the old image and saves the new one.
    """
    agent = db_session.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        return jsonify({"error": "Agent not found"}), 404

    if 'file' not in request.files:
        return jsonify({"error": "No file part in the request"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    if file and allowed_file(file.filename):
        # Remove old image
        if agent.image:
            old_image_path = os.path.join(current_app.config['UPLOAD_FOLDER'], agent.image)
            if os.path.exists(old_image_path):
                try:
                    os.remove(old_image_path)
                except Exception as e:
                    print(f"Error removing old image: {e}")

        filename = secure_filename(file.filename)
        
        # Ensure upload folder exists
        os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Update agent in db
        agent.image = filename
        db_session.commit()
        
        return jsonify({"message": "Image updated successfully", "image": filename}), 200
    
    return jsonify({"error": "File type not allowed"}), 400
