"""
Shared pytest fixtures for the TextCraft test suite.
"""
import os
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock
import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def temp_file(temp_dir):
    """Create a temporary file in the temp directory."""
    file_path = temp_dir / "test_file.txt"
    file_path.write_text("test content")
    return file_path


@pytest.fixture
def mock_openai_client():
    """Mock OpenAI client for testing."""
    mock_client = Mock()
    mock_response = Mock()
    mock_response.choices = [Mock()]
    mock_response.choices[0].message.content = "Test response"
    mock_client.chat.completions.create.return_value = mock_response
    return mock_client


@pytest.fixture
def mock_environment():
    """Mock environment configuration."""
    return {
        'api_key': 'test-api-key',
        'model': 'gpt-3.5-turbo',
        'temperature': 0.7,
        'max_tokens': 150
    }


@pytest.fixture
def sample_crafting_tree():
    """Sample crafting tree data for testing."""
    return {
        'nodes': [
            {'id': 'wood', 'type': 'resource', 'available': True},
            {'id': 'stick', 'type': 'craft', 'recipe': ['wood'], 'available': False}
        ],
        'edges': [
            {'from': 'wood', 'to': 'stick', 'quantity': 2}
        ]
    }


@pytest.fixture
def mock_alfworld_env():
    """Mock AlfWorld environment for testing."""
    mock_env = MagicMock()
    mock_env.reset.return_value = ("Initial observation", {})
    mock_env.step.return_value = ("Step observation", 0, False, {})
    return mock_env


@pytest.fixture
def mock_textcraft_env():
    """Mock TextCraft environment for testing."""
    mock_env = MagicMock()
    mock_env.reset.return_value = "Initial state"
    mock_env.step.return_value = ("New state", 0, False, {})
    return mock_env


@pytest.fixture
def sample_prompt_data():
    """Sample prompt data for testing."""
    return {
        'system': 'You are a helpful assistant for text-based games.',
        'examples': [
            {'input': 'look around', 'output': 'You see a room with furniture.'},
            {'input': 'take key', 'output': 'You pick up the key.'}
        ]
    }


@pytest.fixture
def mock_file_system(tmp_path, monkeypatch):
    """Mock file system operations."""
    monkeypatch.chdir(tmp_path)
    return tmp_path


@pytest.fixture(autouse=True)
def clean_environment():
    """Clean environment variables before and after tests."""
    # Store original values
    original_env = os.environ.copy()
    
    yield
    
    # Restore original environment
    os.environ.clear()
    os.environ.update(original_env)


@pytest.fixture
def mock_json_response():
    """Mock JSON response for API testing."""
    return {
        'status': 'success',
        'data': {
            'action': 'move north',
            'confidence': 0.95,
            'reasoning': 'The description suggests a door to the north.'
        }
    }


# Pytest configuration hooks
def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "unit: mark test as a unit test"
    )
    config.addinivalue_line(
        "markers", "integration: mark test as an integration test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )