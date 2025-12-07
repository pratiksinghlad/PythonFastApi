"""
Middleware module for request processing.
"""
import uuid
import logging
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

logger = logging.getLogger(__name__)


class RequestIdMiddleware(BaseHTTPMiddleware):
    """
    Middleware to handle X-Request-Id header propagation.
    - If X-Request-Id header is present, use it
    - If not present, generate a new UUID
    - Include the request ID in the response headers
    """
    
    async def dispatch(self, request: Request, call_next) -> Response:
        # Get or generate request ID
        request_id = request.headers.get("X-Request-Id")
        if not request_id:
            request_id = str(uuid.uuid4())
        
        # Store request ID in request state for access by endpoints
        request.state.request_id = request_id
        
        # Log the request with the request ID
        logger.info(
            f"[{request_id}] {request.method} {request.url.path}"
        )
        
        # Process the request
        response = await call_next(request)
        
        # Add request ID to response headers
        response.headers["X-Request-Id"] = request_id
        
        return response
