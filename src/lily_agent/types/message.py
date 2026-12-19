from typing import Optional
from pydantic import BaseModel

from .agents import Role

class Message(BaseModel):
    role: Role
    content: str | list | dict
    tool_call_id: Optional[str] = None

