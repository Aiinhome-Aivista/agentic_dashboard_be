from flask import send_from_directory, jsonify, current_app
from database.db_config import db_session
from database.schema import Agent

def get_image(agent_id):
    """
    API to get the image for a specific agent.
    """
    agent = db_session.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        return jsonify({"error": "Agent not found"}), 404

    if not agent.image:
        return jsonify({"error": "No image associated with this agent"}), 404

    upload_folder = current_app.config.get('UPLOAD_FOLDER')
    return send_from_directory(upload_folder, agent.image)
