from pydantic import BaseModel, PrivateAttr, ConfigDict
from .message import Message
from typing import Optional, Literal, List, Any

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..tools import Tool


class ToolCall(BaseModel):
    id: str
    name: str
    input: dict
    description: Optional[str] = None

class ToolCallResult(BaseModel):
    id: str
    name: str
    input: dict
    result: Message
    _tool: "Tool | None" = PrivateAttr(default=None)

class ToolCallsRequested(BaseModel):
    kind: Literal["tool_calls_requested"] = "tool_calls_requested"
    tool_calls: List[ToolCall]


class ToolCallsCompleted(BaseModel):
    kind: Literal["tool_calls_completed"] = "tool_calls_completed"
    results: List[ToolCallResult]

class ToolResult(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    id: str
    name: str
    args: dict
    results: Any
    exception: Optional[Exception]