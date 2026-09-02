from flask import request, jsonify
from database.db_config import db_session
from database.schema import Agent

def update_agent(agent_id):
    """
    Logic to update an existing agent's details.
    """
    agent = db_session.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        return jsonify({"error": "Agent not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    if 'agent_name' in data:
        agent.agent_name = data['agent_name']
    if 'agent_url' in data:
        agent.agent_url = data['agent_url']
    if 'agent_number' in data:
        agent.agent_number = data['agent_number']
    if 'image' in data:
        agent.image = data['image']
    if 'is_visible' in data:
        agent.is_visible = data['is_visible']

    db_session.commit()
    return jsonify(agent.to_dict()), 200
