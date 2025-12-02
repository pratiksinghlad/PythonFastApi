"""
MCP API endpoints for processing requests.
"""
import uuid
import logging
from fastapi import APIRouter, Request, Depends, HTTPException, status
from fastapi.responses import JSONResponse

from app.schemas.mcp import (
    MCPProcessRequest,
    MCPProcessResponse,
    MCPHealthResponse,
    MCPErrorResponse
)
from app.service.mcp_service import MCPService, get_mcp_service
from app.exceptions.mcp_exceptions import MCPBaseException, MCPValidationError

logger = logging.getLogger(__name__)

router = APIRouter()


def get_request_id(request: Request) -> str:
    """
    Extract or generate request ID from the request.
    Uses X-Request-Id header if present, otherwise generates a new UUID.
    """
    request_id = request.headers.get("X-Request-Id")
    if not request_id:
        request_id = str(uuid.uuid4())
    return request_id


@router.get(
    "/health",
    response_model=MCPHealthResponse,
    summary="MCP Health Check",
    description="Check the health status of the MCP service."
)
async def mcp_health():
    """
    Health check endpoint for the MCP service.
    Returns {"status": "ok"} when the service is healthy.
    """
    return MCPHealthResponse(status="ok")


@router.post(
    "/process",
    response_model=MCPProcessResponse,
    responses={
        200: {"description": "Processing completed successfully"},
        400: {"model": MCPErrorResponse, "description": "Validation error"},
        500: {"model": MCPErrorResponse, "description": "Processing error"}
    },
    summary="Process MCP Request",
    description="Process a batch of items and return structured results."
)
async def mcp_process(
    request: Request,
    body: MCPProcessRequest,
    service: MCPService = Depends(get_mcp_service)
):
    """
    Process an MCP request containing multiple items.
    
    - **payload**: Contains items to process
    - Each item has an **id** and optional **fail** flag
    - Returns processing results with success/failure status for each item
    """
    request_id = get_request_id(request)
    logger.info(f"Received MCP process request: {request_id}")
    
    try:
        response = service.process_request(body, request_id)
        return response
    except MCPValidationError as e:
        logger.warning(f"Validation error for request {request_id}: {e.message}")
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=MCPErrorResponse(
                error=e.error_code,
                message=e.message,
                request_id=request_id,
                details=e.details
            ).model_dump(),
            headers={"X-Request-Id": request_id}
        )
    except MCPBaseException as e:
        logger.error(f"MCP error for request {request_id}: {e.message}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=MCPErrorResponse(
                error=e.error_code,
                message=e.message,
                request_id=request_id,
                details=e.details
            ).model_dump(),
            headers={"X-Request-Id": request_id}
        )
    except Exception as e:
        logger.exception(f"Unexpected error for request {request_id}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=MCPErrorResponse(
                error="INTERNAL_ERROR",
                message="An unexpected error occurred",
                request_id=request_id
            ).model_dump(),
            headers={"X-Request-Id": request_id}
        )
