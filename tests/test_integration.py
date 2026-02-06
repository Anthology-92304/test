"""
Integration tests for the Flask application
"""
import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src'))

from app import app, tasks_db


@pytest.fixture
def client():
    """Create a test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
    tasks_db.clear()


class TestTaskWorkflow:
    """Test complete task workflow"""
    
    def test_create_and_complete_task_workflow(self, client):
        """Test creating, retrieving, updating, and deleting a task"""
        # Create a task
        task_data = {
            "title": "Complete Task",
            "description": "Complete integration test"
        }
        create_response = client.post('/tasks', json=task_data)
        assert create_response.status_code == 201
        task_id = create_response.json['id']
        
        # Retrieve the task
        get_response = client.get(f'/tasks/{task_id}')
        assert get_response.status_code == 200
        assert get_response.json['completed'] is False
        
        # Mark as completed
        update_response = client.put(f'/tasks/{task_id}', json={"completed": True})
        assert update_response.status_code == 200
        assert update_response.json['completed'] is True
        
        # Delete the task
        delete_response = client.delete(f'/tasks/{task_id}')
        assert delete_response.status_code == 204
        
        # Verify deletion
        final_response = client.get(f'/tasks/{task_id}')
        assert final_response.status_code == 404
    
    def test_multiple_tasks_management(self, client):
        """Test managing multiple tasks"""
        # Create multiple tasks
        tasks = [
            {"title": "Task 1", "description": "First task"},
            {"title": "Task 2", "description": "Second task"},
            {"title": "Task 3", "description": "Third task"}
        ]
        
        created_ids = []
        for task in tasks:
            response = client.post('/tasks', json=task)
            assert response.status_code == 201
            created_ids.append(response.json['id'])
        
        # Retrieve all tasks
        all_tasks_response = client.get('/tasks')
        assert all_tasks_response.status_code == 200
        assert len(all_tasks_response.json) == 3
        
        # Update one task
        update_response = client.put(f'/tasks/{created_ids[1]}', 
                                     json={"completed": True})
        assert update_response.status_code == 200
        
        # Verify all tasks
        all_tasks_response = client.get('/tasks')
        tasks_list = all_tasks_response.json
        assert tasks_list[1]['completed'] is True
    
    def test_error_handling_flow(self, client):
        """Test error handling in workflow"""
        # Try to get non-existent task
        response = client.get('/tasks/999')
        assert response.status_code == 404
        
        # Try to update non-existent task
        response = client.put('/tasks/999', json={"title": "New"})
        assert response.status_code == 404
        
        # Try to delete non-existent task
        response = client.delete('/tasks/999')
        assert response.status_code == 404
        
        # Create valid task
        valid_task = client.post('/tasks', json={"title": "Valid Task"})
        assert valid_task.status_code == 201
        
        # Verify task list has one task
        all_tasks = client.get('/tasks')
        assert all_tasks.status_code == 200
        assert len(all_tasks.json) == 1


class TestAPIRobustness:
    """Test API robustness"""
    
    def test_task_with_empty_description(self, client):
        """Test creating task with empty description"""
        response = client.post('/tasks', json={"title": "Task"})
        assert response.status_code == 201
        assert response.json['description'] == ''
    
    def test_task_with_special_characters(self, client):
        """Test task with special characters"""
        task = {
            "title": "Task with spëcial çharacters",
            "description": "Test @ with émojis 🎉"
        }
        response = client.post('/tasks', json=task)
        assert response.status_code == 201
        assert response.json['title'] == task['title']
    
    def test_task_with_long_content(self, client):
        """Test task with long content"""
        long_title = "A" * 1000
        task = {
            "title": long_title,
            "description": "B" * 2000
        }
        response = client.post('/tasks', json=task)
        assert response.status_code == 201
        assert response.json['title'] == long_title
    
    def test_concurrent_task_ids(self, client):
        """Test that task IDs increment correctly"""
        ids = []
        for i in range(5):
            response = client.post('/tasks', json={"title": f"Task {i}"})
            ids.append(response.json['id'])
        
        # IDs should be sequential
        assert ids == [1, 2, 3, 4, 5]
