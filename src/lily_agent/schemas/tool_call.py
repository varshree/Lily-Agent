from pydantic import BaseModel, PrivateAttr
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..tools import Tool
from ..schemas.message import Message
from typing import Optional, Literal, List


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