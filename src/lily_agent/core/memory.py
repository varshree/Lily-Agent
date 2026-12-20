from ..vectorstore.vector_store import VectorRetrieval
from ..types import MemoryStore

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from uuid import UUID

class MemoryBase(ABC):
    @abstractmethod
    async def push(
        self,
        text: str, 
        agent_id: UUID,
        user_id: Optional[UUID | int] = None,
        metadata: Optional[dict] = {}
    ) -> MemoryStore:
        raise NotImplementedError

    @abstractmethod
    async def retrieve(
        self, 
        query: str, 
        filters: Optional[Dict[str, Any]] = None, 
        k: int = 5
    ) -> List[VectorRetrieval]:
        raise NotImplementedError


    @abstractmethod
    async def delete(self, filters: Optional[Dict[str, Any]] = None) -> None:
        raise NotImplementedError


    @abstractmethod
    async def clear(self, **kwargs) -> None:
        raise NotImplementedError