import sys
import json
import sys

# Ensure we can import from local folders
sys.path.append(".")

# Attempt to import rich, handling the case where it's not installed
try:
    from rich.console import Console
    from rich.panel import Panel
    rich_installed = True
except ImportError:
    rich_installed = False
    print("Warning: 'rich' library not found. formatting will be basic.")

from runtime.agent import AgentRuntime

if rich_installed:
    console = Console()
else:
    console = None

def main():
    title = "Onebeam AI Agent Runtime - Intern Demo"
    if rich_installed:
        console.print(Panel.fit(title, style="bold blue"))
    else:
        print(f"*** {title} ***")

    # 1. Define a standard Agent Configuration
    base_config = {
        "name": "workflow-agent",
        "model": "claude-opus-4.6", # Default model
        "instructions": "Create workflows safely for Onebeam apps",
        "allowedTools": ["createWorkflow", "readTask"], # Allowed tools
        "outputSchema": "WorkflowDefinition"
    }

    while True:
        # User-Selectable Model Interface
        if rich_installed:
            console.print("\n[bold]Select AI Model for this run:[/bold]")
        else:
            print("\nSelect AI Model for this run:")
            
        print("1. GPT-5.2")
        print("2. Claude Opus 4.6")
        print("3. Gemini 3")
        print("q. Quit")
        
        choice = input("Choice: ")
        
        if choice.lower() == 'q':
            break

        # 2. Runtime Override Logic
        current_config = base_config.copy()
        
        if choice == '1':
            current_config["model"] = "gpt-5.2"
        elif choice == '2':
            current_config["model"] = "claude-opus-4.6"
        elif choice == '3':
            current_config["model"] = "gemini-3"
        else:
            print("Invalid choice, defaulting to Claude.")
            
        # Initialize Runtime
        try:
            runtime = AgentRuntime(current_config)
            
            # User Input
            user_query = input("\nEnter your request (e.g., 'Create a workflow for overdue tasks'): ")
            if not user_query.strip(): 
                user_query = "Create a workflow for overdue tasks"

            # --- PART 3: DISCUSSION VS EXECUTION (SAFETY LAYER) ---
            
            # Step 1: PLAN (Discussion Mode)
            plan = runtime.plan(user_query)
            
            if rich_installed:
                console.print("\n[yellow]--- Plan Proposed by AI ---[/yellow]")
            else:
                print("\n--- Plan Proposed by AI ---")
                
            print(f"Model Used: {runtime.provider.model_name}")
            
            # Show the structured tool calls
            if plan.tool_calls:
                print(f"Proposed Actions: {json.dumps(plan.tool_calls, indent=2)}")
            else:
                print(f"Response: {plan.raw_response}")
            
            # Step 2: EXECUTE (Execution Mode)
            if plan.tool_calls:
                confirm = input("\nDo you want to EXECUTE this plan? (y/n): ")
                
                if confirm.lower() == 'y':
                    runtime.execute(plan)
                    if rich_installed:
                        console.print("[green]Execution Complete. Logged to system.[/green]")
                    else:
                        print("Execution Complete. Logged to system.")
                else:
                    if rich_installed:
                        console.print("[red]Execution Aborted by User.[/red]")
                    else:
                        print("Execution Aborted by User.")
                
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()