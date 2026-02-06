"""
Request/Response Validation Module

Provides decorators and utilities for validating API requests and responses.
"""

from functools import wraps
from typing import Dict, Any, Callable, List
from flask import request, jsonify


class ValidationError(Exception):
    """Raised when validation fails"""
    pass


class RequestValidator:
    """Validate incoming API requests"""
    
    @staticmethod
    def validate_json_content_type(func: Callable) -> Callable:
        """Ensure request has JSON content type"""
        @wraps(func)
        def wrapper(*args, **kwargs):
            if request.method in ['POST', 'PUT', 'PATCH']:
                if not request.is_json:
                    return jsonify({'error': 'Content-Type must be application/json'}), 400
            return func(*args, **kwargs)
        return wrapper
    
    @staticmethod
    def validate_required_fields(required_fields: List[str]) -> Callable:
        """Ensure request JSON contains all required fields"""
        def decorator(func: Callable) -> Callable:
            @wraps(func)
            def wrapper(*args, **kwargs):
                if request.method in ['POST', 'PUT', 'PATCH']:
                    data = request.get_json() or {}
                    missing_fields = [field for field in required_fields if field not in data]
                    
                    if missing_fields:
                        return jsonify({
                            'error': f'Missing required fields: {", ".join(missing_fields)}'
                        }), 400
                
                return func(*args, **kwargs)
            return wrapper
        return decorator
    
    @staticmethod
    def validate_field_types(field_types: Dict[str, type]) -> Callable:
        """Validate field types in request JSON"""
        def decorator(func: Callable) -> Callable:
            @wraps(func)
            def wrapper(*args, **kwargs):
                if request.method in ['POST', 'PUT', 'PATCH']:
                    data = request.get_json() or {}
                    errors = []
                    
                    for field, expected_type in field_types.items():
                        if field in data and not isinstance(data[field], expected_type):
                            errors.append(
                                f'{field} must be {expected_type.__name__}, '
                                f'got {type(data[field]).__name__}'
                            )
                    
                    if errors:
                        return jsonify({'error': '; '.join(errors)}), 400
                
                return func(*args, **kwargs)
            return wrapper
        return decorator
    
    @staticmethod
    def validate_field_length(field_lengths: Dict[str, tuple]) -> Callable:
        """Validate field string length (min, max)"""
        def decorator(func: Callable) -> Callable:
            @wraps(func)
            def wrapper(*args, **kwargs):
                if request.method in ['POST', 'PUT', 'PATCH']:
                    data = request.get_json() or {}
                    errors = []
                    
                    for field, (min_len, max_len) in field_lengths.items():
                        if field in data and isinstance(data[field], str):
                            length = len(data[field])
                            if length < min_len:
                                errors.append(f'{field} must be at least {min_len} characters')
                            elif length > max_len:
                                errors.append(f'{field} must be at most {max_len} characters')
                    
                    if errors:
                        return jsonify({'error': '; '.join(errors)}), 400
                
                return func(*args, **kwargs)
            return wrapper
        return decorator


class ResponseFormatter:
    """Format and validate API responses"""
    
    @staticmethod
    def success_response(data: Any, status_code: int = 200, message: str = None):
        """Format a successful response"""
        response = {
            'success': True,
            'data': data
        }
        if message:
            response['message'] = message
        return jsonify(response), status_code
    
    @staticmethod
    def error_response(error: str, status_code: int = 400, details: Dict = None):
        """Format an error response"""
        response = {
            'success': False,
            'error': error
        }
        if details:
            response['details'] = details
        return jsonify(response), status_code
    
    @staticmethod
    def paginated_response(items: List, total: int, page: int, per_page: int):
        """Format a paginated response"""
        return jsonify({
            'success': True,
            'data': items,
            'pagination': {
                'total': total,
                'page': page,
                'per_page': per_page,
                'pages': (total + per_page - 1) // per_page
            }
        }), 200


if __name__ == '__main__':
    # Example usage
    from flask import Flask
    
    app = Flask(__name__)
    
    @app.route('/users', methods=['POST'])
    @RequestValidator.validate_json_content_type
    @RequestValidator.validate_required_fields(['name', 'email'])
    @RequestValidator.validate_field_types({'name': str, 'email': str})
    @RequestValidator.validate_field_length({'name': (1, 100), 'email': (5, 255)})
    def create_user():
        """Create a new user"""
        data = request.get_json()
        return ResponseFormatter.success_response(
            {'id': 1, **data},
            status_code=201,
            message='User created successfully'
        )
    
    print("Validation and response formatting ready!")
