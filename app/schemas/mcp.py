"""
MCP (Message/Model/Processing) Pydantic schemas for request/response validation.
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Any, Dict
from enum import Enum


class ItemStatus(str, Enum):
    """Status of a processed item."""
    SUCCESS = "success"
    FAILED = "failed"


class MCPItem(BaseModel):
    """A single item to be processed."""
    id: str = Field(..., description="Unique identifier for the item")
    fail: bool = Field(default=False, description="If true, simulate a processing failure")
    data: Optional[Dict[str, Any]] = Field(default=None, description="Optional additional data")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"id": "item-1", "fail": False},
                {"id": "item-2", "fail": True, "data": {"key": "value"}}
            ]
        }
    }


class MCPPayload(BaseModel):
    """Payload containing items to process."""
    items: List[MCPItem] = Field(..., description="List of items to process", min_length=1)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"items": [{"id": "1"}, {"id": "2", "fail": True}]}
            ]
        }
    }


class MCPProcessRequest(BaseModel):
    """Request body for MCP processing endpoint."""
    payload: MCPPayload = Field(..., description="The payload containing items to process")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"payload": {"items": [{"id": "1"}, {"id": "2", "fail": True}]}}
            ]
        }
    }


class ProcessedItem(BaseModel):
    """Result of processing a single item."""
    id: str = Field(..., description="The item's unique identifier")
    status: ItemStatus = Field(..., description="Processing status")
    message: str = Field(..., description="Description of the processing result")
    original_data: Optional[Dict[str, Any]] = Field(default=None, description="Original item data if provided")


class MCPProcessResponse(BaseModel):
    """Response from the MCP processing endpoint."""
    request_id: str = Field(..., description="Request ID for tracing")
    processed_count: int = Field(..., description="Number of items processed")
    success_count: int = Field(..., description="Number of successfully processed items")
    failure_count: int = Field(..., description="Number of failed items")
    results: List[ProcessedItem] = Field(..., description="Processing results for each item")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "request_id": "abc-123",
                    "processed_count": 2,
                    "success_count": 1,
                    "failure_count": 1,
                    "results": [
                        {"id": "1", "status": "success", "message": "Processed successfully"},
                        {"id": "2", "status": "failed", "message": "Processing failed as requested"}
                    ]
                }
            ]
        }
    }


class MCPHealthResponse(BaseModel):
    """Response from the MCP health endpoint."""
    status: str = Field(..., description="Health status")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"status": "ok"}
            ]
        }
    }


class MCPErrorResponse(BaseModel):
    """Error response for MCP endpoints."""
    error: str = Field(..., description="Error type")
    message: str = Field(..., description="Error message")
    request_id: Optional[str] = Field(default=None, description="Request ID for tracing")
    details: Optional[Dict[str, Any]] = Field(default=None, description="Additional error details")
