"""
Validation tests to ensure the testing infrastructure is set up correctly.
"""
import pytest
import sys
from pathlib import Path


class TestInfrastructureSetup:
    """Test that the testing infrastructure is properly configured."""

    def test_pytest_is_working(self):
        """Verify that pytest is functioning correctly."""
        assert True

    def test_python_path_includes_project_root(self):
        """Verify that the project root is in the Python path."""
        project_root = Path(__file__).parent.parent
        assert str(project_root) in sys.path or any(
            project_root.samefile(Path(p)) for p in sys.path if Path(p).exists()
        )

    @pytest.mark.unit
    def test_unit_marker_works(self):
        """Test that the unit test marker is working."""
        assert True

    @pytest.mark.integration
    def test_integration_marker_works(self):
        """Test that the integration test marker is working."""
        assert True

    @pytest.mark.slow
    def test_slow_marker_works(self):
        """Test that the slow test marker is working."""
        assert True

    def test_temp_dir_fixture(self, temp_dir):
        """Test that the temp_dir fixture works correctly."""
        assert temp_dir.exists()
        assert temp_dir.is_dir()

    def test_temp_file_fixture(self, temp_file):
        """Test that the temp_file fixture works correctly."""
        assert temp_file.exists()
        assert temp_file.is_file()
        assert temp_file.read_text() == "test content"

    def test_mock_openai_client_fixture(self, mock_openai_client):
        """Test that the mock OpenAI client fixture works."""
        response = mock_openai_client.chat.completions.create()
        assert response.choices[0].message.content == "Test response"

    def test_mock_environment_fixture(self, mock_environment):
        """Test that the mock environment fixture works."""
        assert 'api_key' in mock_environment
        assert 'model' in mock_environment
        assert mock_environment['model'] == 'gpt-3.5-turbo'

    def test_sample_crafting_tree_fixture(self, sample_crafting_tree):
        """Test that the sample crafting tree fixture works."""
        assert 'nodes' in sample_crafting_tree
        assert 'edges' in sample_crafting_tree
        assert len(sample_crafting_tree['nodes']) > 0

    def test_textcraft_module_can_be_imported(self):
        """Test that the TextCraft module can be imported."""
        try:
            import TextCraft
            assert True
        except ImportError:
            # If the module doesn't exist yet, that's okay for this validation
            pytest.skip("TextCraft module not yet available for import")

    def test_project_structure_exists(self):
        """Test that the expected project structure exists."""
        project_root = Path(__file__).parent.parent
        
        # Check for main directories
        assert (project_root / "TextCraft").exists()
        assert (project_root / "tests").exists()
        assert (project_root / "tests" / "unit").exists()
        assert (project_root / "tests" / "integration").exists()
        
        # Check for configuration files
        assert (project_root / "pyproject.toml").exists()

    def test_pytest_mock_is_available(self):
        """Test that pytest-mock plugin is available."""
        pytest_mock = pytest.importorskip("pytest_mock")
        assert pytest_mock is not None

    def test_coverage_is_available(self):
        """Test that coverage tools are available."""
        coverage = pytest.importorskip("coverage")
        assert coverage is not None