from .base import LLMProvider, AgentOutput

class ClaudeProvider(LLMProvider):
    def __init__(self, model_version="claude-opus-4.6"):
        self.model_name = model_version

    def generate_structured_output(self, system_prompt, user_prompt, tools, output_schema):
        print(f"\n[Claude Adapter] Connecting to {self.model_name}...")
        
        # Claude handles tools differently (often XML or JSON mode), 
        # but this adapter normalizes it to our standard AgentOutput.
        
        mock_tool_calls = []
        if "overdue" in user_prompt.lower():
             mock_tool_calls = [{
                "name": "createWorkflow",
                "arguments": {
                    "name": "Claude Overdue Handler",
                    "trigger": "task.overdue_detected",
                    "action": "escalate_priority"
                }
            }]

        return AgentOutput(
            raw_response="Thinking... Plan formulated.",
            tool_calls=mock_tool_calls,
            parsed_json={"status": "success", "provider": "Anthropic"}
        )