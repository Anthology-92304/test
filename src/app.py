"""
Simple Flask API application for testing
"""
from flask import Flask, jsonify, request
from datetime import datetime
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Task:
    """Simple task model"""
    def __init__(self, title: str, description: str = "", completed: bool = False):
        self.id = None
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()

    def to_dict(self):
        """Convert task to dictionary"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }


# In-memory task storage
tasks_db = {}
task_counter = 1


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok"}), 200


@app.route('/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks"""
    logger.info("Getting all tasks")
    return jsonify(list(tasks_db.values())), 200


@app.route('/tasks', methods=['POST'])
def create_task():
    """Create a new task"""
    global task_counter
    
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({"error": "Title is required"}), 400
    
    task = Task(
        title=data.get('title'),
        description=data.get('description', ''),
        completed=data.get('completed', False)
    )
    task.id = task_counter
    task_counter += 1
    
    tasks_db[task.id] = task.to_dict()
    logger.info(f"Created task {task.id}")
    
    return jsonify(task.to_dict()), 201


@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task"""
    if task_id not in tasks_db:
        return jsonify({"error": "Task not found"}), 404
    
    return jsonify(tasks_db[task_id]), 200


@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update a task"""
    if task_id not in tasks_db:
        return jsonify({"error": "Task not found"}), 404
    
    data = request.get_json()
    task = tasks_db[task_id]
    
    if 'title' in data:
        task['title'] = data['title']
    if 'description' in data:
        task['description'] = data['description']
    if 'completed' in data:
        task['completed'] = data['completed']
    
    logger.info(f"Updated task {task_id}")
    return jsonify(task), 200


@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    if task_id not in tasks_db:
        return jsonify({"error": "Task not found"}), 404
    
    del tasks_db[task_id]
    logger.info(f"Deleted task {task_id}")
    return jsonify({"message": "Task deleted"}), 204


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
