"""
MCP Repository module implementing the adapter pattern.
Provides an in-memory storage implementation that can be swapped for persistent storage.
"""
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Any
from datetime import datetime, timezone


class MCPRepositoryInterface(ABC):
    """Abstract base class for MCP repository implementations."""
    
    @abstractmethod
    def save_result(self, request_id: str, item_id: str, result: Dict[str, Any]) -> None:
        """Save a processing result."""
        pass
    
    @abstractmethod
    def get_result(self, request_id: str, item_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a processing result."""
        pass
    
    @abstractmethod
    def get_results_by_request(self, request_id: str) -> List[Dict[str, Any]]:
        """Retrieve all results for a request."""
        pass
    
    @abstractmethod
    def clear(self) -> None:
        """Clear all stored data."""
        pass


class InMemoryRepository(MCPRepositoryInterface):
    """
    In-memory implementation of the MCP repository.
    Suitable for testing and development; replace with persistent storage for production.
    """
    
    def __init__(self):
        self._storage: Dict[str, Dict[str, Dict[str, Any]]] = {}
    
    def save_result(self, request_id: str, item_id: str, result: Dict[str, Any]) -> None:
        """Save a processing result to in-memory storage."""
        if request_id not in self._storage:
            self._storage[request_id] = {}
        
        self._storage[request_id][item_id] = {
            **result,
            "saved_at": datetime.now(timezone.utc).isoformat()
        }
    
    def get_result(self, request_id: str, item_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a specific processing result."""
        request_results = self._storage.get(request_id, {})
        return request_results.get(item_id)
    
    def get_results_by_request(self, request_id: str) -> List[Dict[str, Any]]:
        """Retrieve all results for a given request."""
        request_results = self._storage.get(request_id, {})
        return list(request_results.values())
    
    def clear(self) -> None:
        """Clear all stored data."""
        self._storage.clear()
    
    def get_storage_size(self) -> int:
        """Get the number of requests stored."""
        return len(self._storage)


# Default repository instance
_repository_instance: Optional[InMemoryRepository] = None


def get_repository() -> InMemoryRepository:
    """Get the singleton repository instance."""
    global _repository_instance
    if _repository_instance is None:
        _repository_instance = InMemoryRepository()
    return _repository_instance


def reset_repository() -> None:
    """Reset the repository instance (useful for testing)."""
    global _repository_instance
    if _repository_instance is not None:
        _repository_instance.clear()
    _repository_instance = None
