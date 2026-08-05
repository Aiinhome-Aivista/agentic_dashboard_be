from flask import jsonify
from database.db_config import db_session
from database.schema import Agent

def get_agents():
    """
    Logic to fetch all stored agents from the database.
    """
    agents = db_session.query(Agent).order_by(Agent.agent_number.asc()).all()
    return jsonify([agent.to_dict() for agent in agents]), 200

def get_agent_by_id(agent_id):
    """
    Logic to fetch a single agent by ID.
    """
    agent = db_session.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        return jsonify({"error": "Agent not found"}), 404
    return jsonify(agent.to_dict()), 200

