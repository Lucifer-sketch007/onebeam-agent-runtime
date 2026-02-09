from typing import List, Dict, Any
from models.base import LLMProvider, ToolDefinition
from models.openai_adapter import OpenAIProvider
from models.claude_adapter import ClaudeProvider
from models.gemini_adapter import GeminiProvider

class AgentRuntime:
    def __init__(self, agent_config: Dict[str, Any]):
        self.name = agent_config["name"]
        self.instructions = agent_config["instructions"]
        self.allowed_tools = agent_config["allowedTools"]
        
        # 1. User-Selectable Model (Part 2 of PDF) 
        model_key = agent_config.get("model", "gpt-5.2")
        self.provider = self._get_provider(model_key)

    def _get_provider(self, model_key: str) -> LLMProvider:
        if "gpt" in model_key:
            return OpenAIProvider(model_version=model_key)
        elif "claude" in model_key:
            return ClaudeProvider(model_version=model_key)
        elif "gemini" in model_key:
            return GeminiProvider(model_version=model_key)
        else:
            raise ValueError(f"Unknown model: {model_key}")

    # --- Phase 1: Discussion / Planning [cite: 117] ---
    def plan(self, user_input: str):
        """
        In Planning mode, the AI reasons and PROPOSES tools, but 
        DOES NOT execute them.
        """
        print(f"--- [PLANNING PHASE] Agent: {self.name} ---")
        
        # In a real app, we would fetch ToolDefinitions here
        # For this demo, we mock the schema
        output = self.provider.generate_structured_output(
            system_prompt=self.instructions,
            user_prompt=user_input,
            tools=[], # Pass real tool definitions here
            output_schema={}
        )
        
        return output

    # --- Phase 2: Execution (Safety Layer) [cite: 126] ---
    def execute(self, plan_output):
        """
        Strict Execution Mode. 
        1. Validates the tools against allowed_tools.
        2. Logs the action.
        3. Executes (Simulated).
        """
        print(f"--- [EXECUTION PHASE] ---")
        
        if not plan_output.tool_calls:
            print("No actions to execute.")
            return

        for call in plan_output.tool_calls:
            tool_name = call["name"]
            
            # CRITICAL: Tool Boundary Enforcement 
            if tool_name not in self.allowed_tools:
                print(f"🛑 BLOCKED: Tool '{tool_name}' is not allowed for this agent!")
                continue
            
            # If allowed, proceed
            print(f"✅ Executing Tool: {tool_name}")
            print(f"   Payload: {call['arguments']}")
            # In real code: actual_function_map[tool_name](**call['arguments'])