import requests
import json
from typing import Dict, Any, Optional, List
from utils.logger import setup_logger
from config.settings import get_config

logger = setup_logger(__name__)

class APIClient:

    def __init__(self):
        self.logger = logger
        config = get_config()
        self.base_url = config.API_BASE_URL
        self.timeout = config.API_TIMEOUT
        self.logger.info("🔧 APIClient initialized successfully")
        self.logger.info(f"🌐 Base URL: {self.base_url}")
        self.logger.info(f"⏱️ Timeout: {self.timeout}s")
    
    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None, params: Optional[Dict] = None, headers: Optional[Dict] = None) -> Dict[str, Any]:
        """Make HTTP request with comprehensive logging."""
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        
        self.logger.info(f"🚀 Starting {method} request to: {url}")
        
        try:
            self.logger.info(f"🌐 API Request: {method} {url}")
            if data:
                self.logger.info(f"📤 Request Data Size: {len(json.dumps(data))} characters")
                self.logger.debug(f"📤 Request Data: {json.dumps(data, indent=2)}")
            if params:
                self.logger.info(f"🔍 Request Params: {params}")
            if headers:
                self.logger.info(f"📋 Request Headers: {headers}")
                
            response = requests.request(
                method=method,
                url=url,
                json=data,
                params=params,
                headers=headers,
                timeout=self.timeout
            )
            
            self.logger.info(f"📥 API Response: {response.status_code} {response.reason}")
            self.logger.info(f"⏱️ Response Time: {response.elapsed.total_seconds():.2f}s")
            
            # Try to parse JSON response
            try:
                response_data = response.json()
                self.logger.info(f"📋 Response Data Size: {len(json.dumps(response_data))} characters")
                self.logger.debug(f"📋 Response Data: {json.dumps(response_data, indent=2)}")
            except json.JSONDecodeError:
                response_data = {"text": response.text}
                self.logger.warning("⚠️ Response is not valid JSON, using text content")

            if response.status_code >= 200 and response.status_code < 300:
                self.logger.info("✅ API call successful")
                return {
                    "success": True,
                    "data": response_data,
                    "status_code": response.status_code
                }
            else:
                self.logger.error(f"❌ API call failed: {response.status_code} {response.reason}")
                return {
                    "success": False,
                    "error": f"API call failed with status {response.status_code}",
                    "details": response_data,
                    "status_code": response.status_code
                }
        except requests.exceptions.Timeout:
            self.logger.error("⏰ API request timeout")
            return {
                "success": False,
                "error": "Request timeout",
                "details": "The API request took too long to complete"
            }
        except requests.exceptions.ConnectionError:
            self.logger.error("🔌 API connection error")
            return {
                "success": False,
                "error": "Connection error",
                "details": "Unable to connect to the API server"
            }
        except Exception as e:
            self.logger.error(f"💥 Unexpected API error: {str(e)}")
            return {
                "success": False,
                "error": "Unexpected error",
                "details": str(e)
            }
    
    def get(self, endpoint: str, headers: Optional[Dict] = None, params: Optional[Dict] = None) -> Dict[str, Any]:
        """Make GET request."""
        return self._make_request("GET", endpoint, params=params, headers=headers)

    def post(self, endpoint: str, data: Optional[Dict] = None, headers: Optional[Dict] = None) -> Dict[str, Any]:
        """Make POST request."""
        return self._make_request("POST", endpoint, data=data, headers=headers)
    
    def put(self, endpoint: str, data: Optional[Dict] = None, headers: Optional[Dict] = None) -> Dict[str, Any]:
        """Make PUT request."""
        return self._make_request("PUT", endpoint, data=data, headers=headers)
    
    def delete(self, endpoint: str, headers: Optional[Dict] = None) -> Dict[str, Any]:
        """Make DELETE request."""
        return self._make_request("DELETE", endpoint, headers=headers)
        
# Specific API methods for different functionalities
class StandardizeAIAPI:
    """
    StandardizeAI specific API methods for different functionalities.
    """
    
    def __init__(self):
        self.client = APIClient()
        self.logger = logger
        self.logger.info("🔧 StandardizeAIAPI initialized successfully")

    def call_superwise_ask_api(self, endpoint: str, data: Optional[Dict] = None, headers: Optional[Dict] = None) -> Dict[str, Any]:
        """Call Superwise Ask API with comprehensive logging."""
        self.logger.info(f"🤖 Calling Superwise Ask API: {endpoint}")
        
        payload = {
            "input": data,
            "chat_history": []
        }
        
        self.logger.info(f"📦 Payload created with input data size: {len(json.dumps(data)) if data else 0} characters")
        self.logger.debug(f"📦 Payload: {json.dumps(payload, indent=2)}")

        result = self.client.post(endpoint, data=payload, headers=headers)
        
        if result.get('success'):
            self.logger.info("🎉 Superwise API call completed successfully")
        else:
            self.logger.error(f"💥 Superwise API call failed: {result.get('error')}")
            
        return result

# Initialize the global API client instance
api_client = StandardizeAIAPI()
logger.info("🌐 Global API client instance created successfully")