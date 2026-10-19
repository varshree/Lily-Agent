from typing import Literal, Union

from pydantic import BaseModel

from .response import LLMResponse
from .tool_call import ToolCallsRequested, ToolCallsCompleted


class TextDelta(BaseModel):
    kind: Literal["text_delta"] = "text_delta"
    text: str


class ThinkingDelta(BaseModel):
    kind: Literal["thinking_delta"] = "thinking_delta"
    text: str


class Done(BaseModel):
    kind: Literal["done"] = "done"
    response: LLMResponse


AdapterStreamEvent = Union[TextDelta, ThinkingDelta, Done]
AgentStreamEvent = Union[TextDelta, ThinkingDelta, ToolCallsRequested, ToolCallsCompleted, Done]