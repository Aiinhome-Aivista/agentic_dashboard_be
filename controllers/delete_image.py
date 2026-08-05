import os
from flask import jsonify, current_app
from database.db_config import db_session
from database.schema import Agent

def delete_image(agent_id):
    """
    API to delete the image of a specific agent.
    """
    agent = db_session.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        return jsonify({"error": "Agent not found"}), 404

    if not agent.image:
        return jsonify({"error": "No image found for this agent"}), 400

    image_path = os.path.join(current_app.config['UPLOAD_FOLDER'], agent.image)
    if os.path.exists(image_path):
        try:
            os.remove(image_path)
        except Exception as e:
            print(f"Error removing image file: {e}")
            return jsonify({"error": "Failed to delete physical file"}), 500
            
    agent.image = None
    db_session.commit()
    
    return jsonify({"message": "Image deleted successfully"}), 200
