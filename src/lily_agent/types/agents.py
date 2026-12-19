from dataclasses import dataclass
from uuid import UUID

from pydantic import BaseModel
from typing import Any, Optional, List, Final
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

class AgentEvents:
    ON_TOOL_CALL_REQUESTED: Final = "on_tool_call_requested"
    ON_TOOL_EXECUTION_STARTED: Final = "on_tool_execution_started"
    ON_TOOL_EXECUTION_COMPLETED: Final = "on_tool_execution_completed"
    ON_TOOL_EXECUTION_FAILED: Final = "on_tool_execution_failed"

    ON_TOOL_LOAD: Final = "on_tool_load"
    ON_TOOL_UNLOAD: Final = "on_tool_unload"


    ON_AGENT_TEXT_RESPONSE: Final = "on_agent_text_response"
    ON_AGENT_TEXT_RESPONSE_STREAM: Final = "on_agent_text_response_stream"

    ON_MEMORY_RETRIEVED: Final = "on_memory_retrieved"
    ON_MEMORY_STORED: Final = "on_memory_stored"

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