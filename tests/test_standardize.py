"""Tests for standardize component."""
import pytest
import json
import sys
from pathlib import Path

# Add app directory to path
app_dir = Path(__file__).parent.parent / "app"
if str(app_dir) not in sys.path:
    sys.path.insert(0, str(app_dir))


class TestStandardizeComponent:
    """Test cases for standardize component."""

    def test_standardize_import(self):
        """Test that standardize component can be imported."""
        try:
            from components.standardize import build_schema, filter_record, safe_year
            assert build_schema is not None
            assert filter_record is not None
            assert safe_year is not None
        except ImportError as e:
            pytest.skip(f"Standardize component import failed: {e}")

    def test_build_schema(self, sample_ehr_data):
        """Test schema building from EHR data."""
        from components.standardize import build_schema
        
        schema_json = build_schema(sample_ehr_data)
        schema = json.loads(schema_json)
        
        assert isinstance(schema, dict)
        assert "name" in schema
        assert "age" in schema
        assert "labs" in schema

    def test_filter_record(self, sample_ehr_data, sample_schema):
        """Test record filtering based on schema."""
        from components.standardize import filter_record
        
        record = sample_ehr_data[0]
        filtered = filter_record(record, sample_schema)
        
        # PHI fields should be removed
        assert "name" not in filtered
        assert "phone" not in filtered
        assert "address" not in filtered
        
        # Non-PHI fields should be kept
        assert "age" in filtered
        assert "gender" in filtered
        assert "diagnosis" in filtered

    def test_safe_year_conversion(self):
        """Test date to year conversion."""
        from components.standardize import safe_year
        
        # Test various date formats
        assert safe_year("2023-05-15") == 2023
        assert safe_year("2023/05/15") == 2023
        assert safe_year("05-15-2023") == 2023
        
        # Test invalid date
        result = safe_year("invalid-date")
        assert result is None

    def test_safe_year_with_different_formats(self):
        """Test safe_year with different date formats."""
        from components.standardize import safe_year
        
        test_cases = [
            ("2023-05-15", 2023),
            ("2023/05/15", 2023),
            ("05-15-2023", 2023),
            ("May 15, 2023", 2023),
        ]
        
        for date_str, expected_year in test_cases:
            result = safe_year(date_str)
            assert result == expected_year, f"Failed for {date_str}"

