from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from pydantic import BaseModel

# --- Data Structures for Type Safety ---

class ToolDefinition(BaseModel):
    name: str
    description: str
    parameters: Dict[str, Any]  # JSON Schema for args

class AgentOutput(BaseModel):
    raw_response: str
    tool_calls: List[Dict[str, Any]] = [] # Structured tool calls
    parsed_json: Optional[Dict[str, Any]] = None

# --- The Unified Interface [Source: 39] ---
class LLMProvider(ABC):
    """
    Abstract Base Class that enforces one common interface 
    for all AI models (OpenAI, Anthropic, Gemini).
    """
    
    @abstractmethod
    def generate_structured_output(
        self, 
        system_prompt: str, 
        user_prompt: str, 
        tools: List[ToolDefinition],
        output_schema: Dict[str, Any]
    ) -> AgentOutput:
        pass