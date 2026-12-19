from dataclasses import dataclass
from uuid import UUID

from pydantic import BaseModel
from typing import Any, Optional, List
from enum import Enum

from .agents import AgentInfo
from .tools import ToolCallResult
from .tools import ToolCall

class ResponseType(str, Enum):
    Text = "text"
    ToolCall = "tool_call"
    Stop = "stop"

class Role(str, Enum):
    System = "system"
    User = "user"
    Assistant = "assistant"
    ToolResult = "tool_result"

@dataclass
class AgentInfo:
    id: UUID
    key: str
    name: str
    role: Role
    prompt: str

    @property
    def system_prompt(self) -> str:
        return f"{self.role}\n\n{self.prompt}"

class LLMResponse(BaseModel):
    type: ResponseType
    content: Optional[str] = None
    raw: Any = None
    tool_calls: Optional[List[ToolCall]] = None

class AgentResponse(LLMResponse):
    agent: AgentInfo
    tool_call_result: Optional[List[ToolCallResult]] = None