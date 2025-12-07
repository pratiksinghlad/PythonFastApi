"""
MCP Service module containing business logic for processing requests.
"""
import logging
from typing import List

from app.schemas.mcp import (
    MCPItem,
    MCPProcessRequest,
    MCPProcessResponse,
    ProcessedItem,
    ItemStatus
)
from app.repository.mcp_repository import MCPRepositoryInterface, get_repository
from app.exceptions.mcp_exceptions import MCPProcessingError

logger = logging.getLogger(__name__)


class MCPService:
    """
    Service class containing business logic for MCP processing.
    Uses a repository for storing results (pluggable storage adapter).
    """
    
    def __init__(self, repository: MCPRepositoryInterface = None):
        """
        Initialize the MCP service with an optional repository.
        If no repository is provided, uses the default in-memory repository.
        """
        self.repository = repository or get_repository()
    
    def process_item(self, item: MCPItem, request_id: str) -> ProcessedItem:
        """
        Process a single item.
        
        Args:
            item: The item to process
            request_id: The request ID for tracing
            
        Returns:
            ProcessedItem with the processing result
        """
        logger.info(f"Processing item {item.id} for request {request_id}")
        
        # Simulate processing - if fail flag is set, mark as failed
        if item.fail:
            result = ProcessedItem(
                id=item.id,
                status=ItemStatus.FAILED,
                message="Processing failed as requested",
                original_data=item.data
            )
        else:
            result = ProcessedItem(
                id=item.id,
                status=ItemStatus.SUCCESS,
                message="Processed successfully",
                original_data=item.data
            )
        
        # Save result to repository
        self.repository.save_result(
            request_id=request_id,
            item_id=item.id,
            result=result.model_dump()
        )
        
        return result
    
    def process_request(self, request: MCPProcessRequest, request_id: str) -> MCPProcessResponse:
        """
        Process an MCP request containing multiple items.
        
        Args:
            request: The MCP process request
            request_id: The request ID for tracing
            
        Returns:
            MCPProcessResponse with results for all items
        """
        logger.info(f"Processing request {request_id} with {len(request.payload.items)} items")
        
        results: List[ProcessedItem] = []
        success_count = 0
        failure_count = 0
        
        for item in request.payload.items:
            try:
                result = self.process_item(item, request_id)
                results.append(result)
                
                if result.status == ItemStatus.SUCCESS:
                    success_count += 1
                else:
                    failure_count += 1
                    
            except Exception as e:
                logger.error(f"Error processing item {item.id}: {e}")
                failure_count += 1
                results.append(ProcessedItem(
                    id=item.id,
                    status=ItemStatus.FAILED,
                    message=f"Unexpected error: {str(e)}",
                    original_data=item.data
                ))
        
        response = MCPProcessResponse(
            request_id=request_id,
            processed_count=len(results),
            success_count=success_count,
            failure_count=failure_count,
            results=results
        )
        
        logger.info(
            f"Request {request_id} completed: "
            f"{success_count} success, {failure_count} failures"
        )
        
        return response


# Default service instance factory
def get_mcp_service() -> MCPService:
    """Get an MCP service instance."""
    return MCPService()
