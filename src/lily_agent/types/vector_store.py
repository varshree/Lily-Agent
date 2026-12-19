from dataclasses import dataclass
from pydantic import BaseModel
from uuid import UUID
from typing import Optional, List

class MemoryStore(BaseModel):
    user_id: Optional[UUID | int]
    agent_id: UUID
    metadata: dict
    user_query: str
    facts: List[str]

@dataclass
class VectorRetrieval:
    id: str
    text: str
    embedding: Optional[List[float]]
    user_id: str
    agent_id: str
    metadata: Optional[dict]