"""Test configuration."""
import pytest
from fastapi.testclient import TestClient
from app import app


@pytest.fixture
def client():
    """Test client fixture."""
    return TestClient(app)
