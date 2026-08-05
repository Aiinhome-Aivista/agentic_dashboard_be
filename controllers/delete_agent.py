from flask import jsonify
from database.db_config import db_session
from database.schema import Agent
import os
from flask import current_app

def delete_agent(agent_id):
    """
    Logic to delete an agent from the database.
    Also removes the associated image file if it exists.
    """
    agent = db_session.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        return jsonify({"error": "Agent not found"}), 404

    # If the agent has an image, remove the physical file
    if agent.image:
        image_path = os.path.join(current_app.config['UPLOAD_FOLDER'], agent.image)
        if os.path.exists(image_path):
            try:
                os.remove(image_path)
            except Exception as e:
                print(f"Error removing image file: {e}")

    db_session.delete(agent)
    db_session.commit()
    
    return jsonify({"message": "Agent deleted successfully"}), 200
