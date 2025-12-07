"""
Unit tests for MCP API endpoints.
"""
import pytest
from fastapi.testclient import TestClient

from app.repository.mcp_repository import reset_repository


@pytest.fixture(autouse=True)
def reset_repo():
    """Reset the repository before each test."""
    reset_repository()
    yield
    reset_repository()


@pytest.fixture
def client(test_app):
    """Create a test client for the FastAPI app."""
    return TestClient(test_app)


class TestMCPHealthEndpoint:
    """Tests for the /mcp/health endpoint."""
    
    def test_health_returns_ok(self, client):
        """Test that health endpoint returns status ok."""
        response = client.get("/api/v1/mcp/health")
        
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
    
    def test_health_includes_request_id_in_response(self, client):
        """Test that response includes X-Request-Id header."""
        response = client.get("/api/v1/mcp/health")
        
        assert "X-Request-Id" in response.headers
        assert response.headers["X-Request-Id"] is not None


class TestMCPProcessEndpoint:
    """Tests for the /mcp/process endpoint."""
    
    def test_process_single_item_success(self, client):
        """Test processing a single item successfully."""
        payload = {
            "payload": {
                "items": [{"id": "item-1"}]
            }
        }
        
        response = client.post("/api/v1/mcp/process", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        assert data["processed_count"] == 1
        assert data["success_count"] == 1
        assert data["failure_count"] == 0
        assert len(data["results"]) == 1
        assert data["results"][0]["id"] == "item-1"
        assert data["results"][0]["status"] == "success"
    
    def test_process_multiple_items(self, client):
        """Test processing multiple items."""
        payload = {
            "payload": {
                "items": [
                    {"id": "item-1"},
                    {"id": "item-2"},
                    {"id": "item-3"}
                ]
            }
        }
        
        response = client.post("/api/v1/mcp/process", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        assert data["processed_count"] == 3
        assert data["success_count"] == 3
        assert data["failure_count"] == 0
    
    def test_process_item_with_fail_flag(self, client):
        """Test that items with fail=true are marked as failed."""
        payload = {
            "payload": {
                "items": [
                    {"id": "item-1", "fail": True}
                ]
            }
        }
        
        response = client.post("/api/v1/mcp/process", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        assert data["processed_count"] == 1
        assert data["success_count"] == 0
        assert data["failure_count"] == 1
        assert data["results"][0]["status"] == "failed"
        assert "failed as requested" in data["results"][0]["message"]
    
    def test_process_mixed_success_and_failure(self, client):
        """Test processing items with mixed results."""
        payload = {
            "payload": {
                "items": [
                    {"id": "item-1"},
                    {"id": "item-2", "fail": True},
                    {"id": "item-3"}
                ]
            }
        }
        
        response = client.post("/api/v1/mcp/process", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        assert data["processed_count"] == 3
        assert data["success_count"] == 2
        assert data["failure_count"] == 1
    
    def test_process_item_with_data(self, client):
        """Test that optional data is preserved in results."""
        payload = {
            "payload": {
                "items": [
                    {"id": "item-1", "data": {"key": "value", "number": 42}}
                ]
            }
        }
        
        response = client.post("/api/v1/mcp/process", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        assert data["results"][0]["original_data"] == {"key": "value", "number": 42}
    
    def test_process_returns_request_id(self, client):
        """Test that response includes request_id."""
        payload = {
            "payload": {
                "items": [{"id": "item-1"}]
            }
        }
        
        response = client.post("/api/v1/mcp/process", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        assert "request_id" in data
        assert data["request_id"] is not None
    
    def test_process_uses_provided_request_id(self, client):
        """Test that provided X-Request-Id is used."""
        custom_request_id = "custom-request-123"
        payload = {
            "payload": {
                "items": [{"id": "item-1"}]
            }
        }
        
        response = client.post(
            "/api/v1/mcp/process",
            json=payload,
            headers={"X-Request-Id": custom_request_id}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["request_id"] == custom_request_id
        assert response.headers["X-Request-Id"] == custom_request_id
    
    def test_process_validates_empty_items(self, client):
        """Test that empty items array is rejected."""
        payload = {
            "payload": {
                "items": []
            }
        }
        
        response = client.post("/api/v1/mcp/process", json=payload)
        
        assert response.status_code == 422  # Validation error
    
    def test_process_validates_missing_payload(self, client):
        """Test that missing payload is rejected."""
        response = client.post("/api/v1/mcp/process", json={})
        
        assert response.status_code == 422  # Validation error
    
    def test_process_validates_missing_item_id(self, client):
        """Test that items without id are rejected."""
        payload = {
            "payload": {
                "items": [{"fail": True}]  # Missing id
            }
        }
        
        response = client.post("/api/v1/mcp/process", json=payload)
        
        assert response.status_code == 422  # Validation error


class TestRequestIdMiddleware:
    """Tests for request ID middleware."""
    
    def test_generates_request_id_when_not_provided(self, client):
        """Test that request ID is generated when not provided."""
        response = client.get("/api/v1/mcp/health")
        
        assert "X-Request-Id" in response.headers
        # Should be a valid UUID format
        request_id = response.headers["X-Request-Id"]
        assert len(request_id) == 36  # UUID format: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
    
    def test_uses_provided_request_id(self, client):
        """Test that provided request ID is preserved."""
        custom_id = "my-custom-request-id"
        
        response = client.get(
            "/api/v1/mcp/health",
            headers={"X-Request-Id": custom_id}
        )
        
        assert response.headers["X-Request-Id"] == custom_id
