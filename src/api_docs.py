"""
API Documentation Generator

This module provides utilities for generating API documentation
from Flask route definitions.
"""

import json
from typing import Dict, List, Any
from functools import wraps


class APIDocGenerator:
    """Generate API documentation from Flask routes"""
    
    def __init__(self):
        self.routes: Dict[str, Any] = {}
    
    def document(self, endpoint: str, description: str = "", methods: List[str] = None):
        """Decorator to document API endpoints"""
        def decorator(func):
            @wraps(func)
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)
            
            self.routes[endpoint] = {
                "description": description,
                "methods": methods or ["GET"],
                "function": func.__name__,
                "docstring": func.__doc__ or ""
            }
            return wrapper
        return decorator
    
    def generate_markdown(self) -> str:
        """Generate markdown documentation"""
        md = "# API Documentation\n\n"
        
        for endpoint, info in self.routes.items():
            md += f"## {endpoint}\n\n"
            md += f"**Description:** {info['description']}\n\n"
            md += f"**Methods:** {', '.join(info['methods'])}\n\n"
            if info['docstring']:
                md += f"**Details:** {info['docstring']}\n\n"
            md += "\n"
        
        return md
    
    def generate_json(self) -> str:
        """Generate JSON documentation"""
        return json.dumps(self.routes, indent=2)
    
    def get_routes(self) -> Dict[str, Any]:
        """Get all documented routes"""
        return self.routes
    
    def count_routes(self) -> int:
        """Count total documented routes"""
        return len(self.routes)
    
    def get_methods_summary(self) -> Dict[str, int]:
        """Get summary of HTTP methods used"""
        summary = {}
        for info in self.routes.values():
            for method in info['methods']:
                summary[method] = summary.get(method, 0) + 1
        return summary


# Global instance
doc_generator = APIDocGenerator()


def api_endpoint(endpoint: str, description: str = "", methods: List[str] = None):
    """
    Decorator to mark and document an API endpoint
    
    Args:
        endpoint: The endpoint path
        description: Description of what the endpoint does
        methods: List of HTTP methods (default: ["GET"])
    
    Example:
        @api_endpoint("/users", "Get all users", ["GET"])
        def get_users():
            pass
    """
    return doc_generator.document(endpoint, description, methods)


if __name__ == "__main__":
    # Example usage
    gen = APIDocGenerator()
    
    @gen.document("/health", "Health check endpoint", ["GET"])
    def health():
        """Returns the health status of the API"""
        pass
    
    @gen.document("/tasks", "Get all tasks", ["GET"])
    def get_tasks():
        """Retrieve all tasks from the database"""
        pass
    
    print(gen.generate_markdown())
    print("\n" + "="*50 + "\n")
    print(gen.generate_json())
