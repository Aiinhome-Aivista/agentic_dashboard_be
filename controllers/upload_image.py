import os
from flask import request, jsonify, current_app
from werkzeug.utils import secure_filename
from database.db_config import db_session
from database.schema import Agent

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def upload_image(agent_id):
    """
    API to upload an image and associate it with a specific agent.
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
        import time
        original_filename = secure_filename(file.filename)
        # Make filename unique to prevent overwriting images from other agents with the same original filename
        filename = f"{agent_id}_{int(time.time())}_{original_filename}"
        
        # Ensure upload folder exists
        os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Update agent in db
        agent.image = filename
        db_session.commit()
        
        return jsonify({"message": "Image uploaded successfully", "image": filename}), 200
    
    return jsonify({"error": "File type not allowed"}), 400
