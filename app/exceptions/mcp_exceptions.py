"""
MCP exceptions module for domain-specific error handling.
"""
from typing import Optional, Dict, Any


class MCPBaseException(Exception):
    """Base exception for MCP-related errors."""
    
    def __init__(
        self,
        message: str,
        error_code: str = "MCP_ERROR",
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.error_code = error_code
        self.details = details or {}
        super().__init__(self.message)


class MCPValidationError(MCPBaseException):
    """Raised when input validation fails."""
    
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            error_code="MCP_VALIDATION_ERROR",
            details=details
        )


class MCPProcessingError(MCPBaseException):
    """Raised when processing fails."""
    
    def __init__(self, message: str, item_id: Optional[str] = None, details: Optional[Dict[str, Any]] = None):
        error_details = details or {}
        if item_id:
            error_details["item_id"] = item_id
        super().__init__(
            message=message,
            error_code="MCP_PROCESSING_ERROR",
            details=error_details
        )


class MCPRepositoryError(MCPBaseException):
    """Raised when repository operations fail."""
    
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            error_code="MCP_REPOSITORY_ERROR",
            details=details
        )
