"""Pytest configuration and fixtures."""
import pytest
import sys
from pathlib import Path

# Add app directory to path
app_dir = Path(__file__).parent.parent / "app"
if str(app_dir) not in sys.path:
    sys.path.insert(0, str(app_dir))


@pytest.fixture
def sample_ehr_data():
    """Sample EHR data for testing."""
    return [
        {
            "name": "John Doe",
            "age": 45,
            "gender": "Male",
            "date_of_birth": "1978-05-15",
            "phone": "555-1234",
            "address": "123 Main St",
            "diagnosis": "Hypertension",
            "medication": "Lisinopril",
            "labs": {
                "blood_pressure": "140/90",
                "cholesterol": "200"
            }
        }
    ]


@pytest.fixture
def sample_schema():
    """Sample schema for testing."""
    return {
        "name": False,  # Should be removed (PHI)
        "age": True,
        "gender": True,
        "date_of_birth": "change",  # Should be converted to year
        "phone": False,  # Should be removed (PHI)
        "address": False,  # Should be removed (PHI)
        "diagnosis": True,
        "medication": True,
        "labs": {
            "blood_pressure": True,
            "cholesterol": True
        }
    }

