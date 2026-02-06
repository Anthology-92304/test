"""
Pytest configuration and fixtures
"""
import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src'))


def pytest_configure(config):
    """Configure pytest"""
    config.addinivalue_line(
        "markers", "integration: mark test as an integration test"
    )
    config.addinivalue_line(
        "markers", "unit: mark test as a unit test"
    )


@pytest.fixture(scope="session")
def app_config():
    """Provide app configuration for tests"""
    return {
        "TESTING": True,
        "DATABASE": "test.db",
    }
