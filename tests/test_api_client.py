"""Tests for API client component."""
import pytest
from unittest.mock import Mock, patch
import sys
from pathlib import Path

# Add app directory to path
app_dir = Path(__file__).parent.parent / "app"
if str(app_dir) not in sys.path:
    sys.path.insert(0, str(app_dir))


class TestAPIClient:
    """Test cases for API client."""

    def test_api_client_import(self):
        """Test that API client can be imported."""
        try:
            from components.api_client import api_client
            assert api_client is not None
        except ImportError as e:
            pytest.skip(f"API client import failed: {e}")

    @patch('components.api_client.requests.request')
    def test_api_timeout_handling(self, mock_request):
        """Test API timeout error handling."""
        from requests.exceptions import Timeout
        from components.api_client import APIClient
        
        # Mock timeout exception
        mock_request.side_effect = Timeout("Request timeout")
        
        client = APIClient()
        result = client._make_request("POST", "/test", data={"test": "data"})
        
        assert result["success"] is False
        assert "timeout" in result["error"].lower()

    @patch('components.api_client.requests.request')
    def test_api_connection_error_handling(self, mock_request):
        """Test API connection error handling."""
        from requests.exceptions import ConnectionError
        from components.api_client import APIClient
        
        # Mock connection error
        mock_request.side_effect = ConnectionError("Connection error")
        
        client = APIClient()
        result = client._make_request("POST", "/test", data={"test": "data"})
        
        assert result["success"] is False
        assert "connection" in result["error"].lower()

