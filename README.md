# Flask Task API

A simple Task Management API built with Flask for demonstration and testing purposes.

## Features

- Create, read, update, and delete tasks
- Health check endpoint
- Comprehensive unit and integration tests
- CI/CD pipeline with GitHub Actions
- Full test coverage reporting

## Project Structure

```
.
├── src/
│   └── app.py              # Main Flask application
├── tests/
│   ├── test_app.py         # Unit tests
│   └── test_integration.py # Integration tests
├── .github/workflows/
│   └── tests.yml           # GitHub Actions CI configuration
├── requirements.txt        # Project dependencies
├── setup.py               # Setup configuration
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Anthology-92304/test.git
cd test
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python src/app.py
```

The application will start on `http://0.0.0.0:5000`

## API Endpoints

### Health Check
- **GET** `/health` - Returns health status

### Tasks
- **GET** `/tasks` - Get all tasks
- **POST** `/tasks` - Create a new task
  - Request body: `{"title": "...", "description": "...", "completed": false}`
- **GET** `/tasks/<id>` - Get a specific task
- **PUT** `/tasks/<id>` - Update a task
- **DELETE** `/tasks/<id>` - Delete a task

## Testing

### Run all tests
```bash
pytest
```

### Run tests with coverage report
```bash
pytest --cov=src --cov-report=html
```

### Run specific test file
```bash
pytest tests/test_app.py
pytest tests/test_integration.py
```

### Run specific test class
```bash
pytest tests/test_app.py::TestTaskCreation
```

### Run with verbose output
```bash
pytest -v
```

## Test Coverage

The project includes comprehensive tests:

- **Unit Tests** (`test_app.py`): 
  - Health check endpoint
  - Task creation with validation
  - Task retrieval and filtering
  - Task updates
  - Task deletion
  - Model testing

- **Integration Tests** (`test_integration.py`):
  - Complete task workflow (CRUD)
  - Multiple task management
  - Error handling flows
  - API robustness tests

## CI/CD Pipeline

GitHub Actions automatically runs tests on every push and pull request. The workflow:

1. Sets up Python environment
2. Installs dependencies
3. Runs linting checks (if configured)
4. Runs all tests
5. Generates coverage reports

## Example Usage

### Create a task
```bash
curl -X POST http://localhost:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "My Task", "description": "Task description"}'
```

### Get all tasks
```bash
curl http://localhost:5000/tasks
```

### Update a task
```bash
curl -X PUT http://localhost:5000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Delete a task
```bash
curl -X DELETE http://localhost:5000/tasks/1
```

## Requirements

- Python 3.8+
- Flask 3.0.0
- pytest 7.4.3
- pytest-cov 4.1.0

## Development

To set up development environment:

```bash
pip install -r requirements.txt
pip install -e ".[dev]"
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests to ensure everything passes
4. Create a pull request

## License

MIT License - feel free to use this project for learning and testing purposes.

## Contact

For questions or issues, please create an issue on GitHub.
