"""
Unit tests for the Flask application
"""
import pytest
import sys
import os

# Add src to path to import app
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src'))

from app import app, tasks_db, Task


@pytest.fixture
def client():
    """Create a test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
    # Reset the database after each test
    tasks_db.clear()
    global task_counter
    import app as app_module
    app_module.task_counter = 1


@pytest.fixture
def sample_task():
    """Create a sample task for testing"""
    return {
        "title": "Test Task",
        "description": "This is a test task",
        "completed": False
    }


class TestHealth:
    """Test health check endpoint"""
    
    def test_health_check(self, client):
        """Test that health check returns ok"""
        response = client.get('/health')
        assert response.status_code == 200
        assert response.json['status'] == 'ok'


class TestTaskCreation:
    """Test task creation"""
    
    def test_create_task(self, client, sample_task):
        """Test creating a task"""
        response = client.post('/tasks', json=sample_task)
        assert response.status_code == 201
        data = response.json
        assert data['title'] == 'Test Task'
        assert data['description'] == 'This is a test task'
        assert data['id'] == 1
    
    def test_create_task_missing_title(self, client):
        """Test creating a task without title"""
        response = client.post('/tasks', json={"description": "no title"})
        assert response.status_code == 400
        assert 'error' in response.json
    
    def test_create_task_minimal(self, client):
        """Test creating a task with only title"""
        response = client.post('/tasks', json={"title": "Minimal Task"})
        assert response.status_code == 201
        assert response.json['title'] == 'Minimal Task'
        assert response.json['description'] == ''


class TestTaskRetrieval:
    """Test task retrieval"""
    
    def test_get_tasks_empty(self, client):
        """Test getting tasks when empty"""
        response = client.get('/tasks')
        assert response.status_code == 200
        assert response.json == []
    
    def test_get_tasks_with_data(self, client, sample_task):
        """Test getting tasks with data"""
        client.post('/tasks', json=sample_task)
        response = client.get('/tasks')
        assert response.status_code == 200
        assert len(response.json) == 1
        assert response.json[0]['title'] == 'Test Task'
    
    def test_get_task_by_id(self, client, sample_task):
        """Test getting a specific task"""
        create_response = client.post('/tasks', json=sample_task)
        task_id = create_response.json['id']
        
        response = client.get(f'/tasks/{task_id}')
        assert response.status_code == 200
        assert response.json['title'] == 'Test Task'
    
    def test_get_task_not_found(self, client):
        """Test getting a non-existent task"""
        response = client.get('/tasks/999')
        assert response.status_code == 404
        assert 'error' in response.json


class TestTaskUpdate:
    """Test task update"""
    
    def test_update_task_title(self, client, sample_task):
        """Test updating task title"""
        create_response = client.post('/tasks', json=sample_task)
        task_id = create_response.json['id']
        
        update_data = {"title": "Updated Task"}
        response = client.put(f'/tasks/{task_id}', json=update_data)
        assert response.status_code == 200
        assert response.json['title'] == 'Updated Task'
    
    def test_update_task_completion(self, client, sample_task):
        """Test updating task completion status"""
        create_response = client.post('/tasks', json=sample_task)
        task_id = create_response.json['id']
        
        response = client.put(f'/tasks/{task_id}', json={"completed": True})
        assert response.status_code == 200
        assert response.json['completed'] is True
    
    def test_update_nonexistent_task(self, client):
        """Test updating non-existent task"""
        response = client.put('/tasks/999', json={"title": "New Title"})
        assert response.status_code == 404


class TestTaskDeletion:
    """Test task deletion"""
    
    def test_delete_task(self, client, sample_task):
        """Test deleting a task"""
        create_response = client.post('/tasks', json=sample_task)
        task_id = create_response.json['id']
        
        response = client.delete(f'/tasks/{task_id}')
        assert response.status_code == 204
        
        # Verify task is deleted
        get_response = client.get(f'/tasks/{task_id}')
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_task(self, client):
        """Test deleting non-existent task"""
        response = client.delete('/tasks/999')
        assert response.status_code == 404


class TestTaskModel:
    """Test Task model"""
    
    def test_task_creation(self):
        """Test creating a task object"""
        task = Task("Test", "Description")
        assert task.title == "Test"
        assert task.description == "Description"
        assert task.completed is False
    
    def test_task_to_dict(self):
        """Test task to_dict method"""
        task = Task("Test Task", "Test Description", True)
        task_dict = task.to_dict()
        assert task_dict['title'] == 'Test Task'
        assert task_dict['completed'] is True
        assert 'created_at' in task_dict
