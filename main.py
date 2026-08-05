import os
from flask import Flask, jsonify
from database.db_config import db_session, init_db

# Import all controllers
from controllers.create_agent import create_agent
from controllers.get_agents import get_agents, get_agent_by_id
from controllers.update_agent import update_agent
from controllers.delete_agent import delete_agent
from controllers.upload_image import upload_image
from controllers.update_image import update_image
from controllers.delete_image import delete_image
from controllers.get_image import get_image

from flask_cors import CORS

# Initialize Flask application
app = Flask(__name__)
CORS(app)

# Configure upload folder
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# Limit upload size to 16MB
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Initialize database tables
init_db()

@app.teardown_appcontext
def shutdown_session(exception=None):
    """
    Remove database sessions at the end of the request
    or when the application shuts down.
    """
    db_session.remove()

@app.route("/", methods=["GET"])
def read_root():
    """
    Root endpoint to verify the API is running.
    """
    return jsonify({"message": "Welcome to the Agentic AI Dashboard Flask API"}), 200

# --- Agent Endpoints ---

@app.route("/agents/", methods=["POST"])
def route_create_agent():
    return create_agent()

@app.route("/agents/", methods=["GET"])
def route_get_agents():
    return get_agents()

@app.route("/agents/<int:agent_id>", methods=["GET"])
def route_get_agent_by_id(agent_id):
    return get_agent_by_id(agent_id)

@app.route("/agents/<int:agent_id>", methods=["PUT"])
def route_update_agent(agent_id):
    return update_agent(agent_id)

@app.route("/agents/<int:agent_id>", methods=["DELETE"])
def route_delete_agent(agent_id):
    return delete_agent(agent_id)

# --- Image Endpoints ---

@app.route("/agents/<int:agent_id>/image", methods=["GET"])
def route_get_image(agent_id):
    return get_image(agent_id)

@app.route("/agents/<int:agent_id>/image", methods=["POST"])
def route_upload_image(agent_id):
    return upload_image(agent_id)

@app.route("/agents/<int:agent_id>/image", methods=["PUT"])
def route_update_image(agent_id):
    return update_image(agent_id)

@app.route("/agents/<int:agent_id>/image", methods=["DELETE"])
def route_delete_image(agent_id):
    return delete_image(agent_id)

if __name__ == "__main__":
    # Run the Flask development server
    app.run(debug=True, host="0.0.0.0", port=8000)
