from .base import LLMProvider, AgentOutput

class GeminiProvider(LLMProvider):
    def __init__(self, model_version="gemini-3"):
        self.model_name = model_version

    def generate_structured_output(self, system_prompt, user_prompt, tools, output_schema):
        print(f"\n[Gemini Adapter] Connecting to {self.model_name}...")
        
        mock_tool_calls = []
        if "overdue" in user_prompt.lower():
             mock_tool_calls = [{
                "name": "createWorkflow",
                "arguments": {
                    "name": "Gemini Auto-Fix",
                    "trigger": "task.late",
                    "action": "alert_manager"
                }
            }]

        return AgentOutput(
            raw_response="Gemini processing complete.",
            tool_calls=mock_tool_calls,
            parsed_json={"status": "success", "provider": "Google"}
        )