from flask import request, jsonify
from database.db_config import db_session
from database.schema import Agent

def create_agent():
    """
    Logic to create and store a new agent in the database.
    Accepts JSON: agent_name, agent_url, agent_number, image (optional)
    """
    data = request.get_json()
    if not data or not all(k in data for k in ("agent_name", "agent_url", "agent_number")):
        return jsonify({"error": "Missing required fields (agent_name, agent_url, agent_number)"}), 400

    new_agent = Agent(
        agent_name=data['agent_name'],
        agent_url=data['agent_url'],
        agent_number=data['agent_number'],
        image=data.get('image'),
        is_visible=data.get('is_visible', True)
    )
    
    db_session.add(new_agent)
    db_session.commit()
    
    return jsonify(new_agent.to_dict()), 201
