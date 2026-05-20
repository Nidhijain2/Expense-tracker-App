import json
import requests
from anthropic import Anthropic
from config import Config
from datetime import date

client = Anthropic(api_key=Config.ANTHROPIC_API_KEY)
MCP_URL = Config.MCP_SERVER_URL

# ==============================================================
# MCP tool definitions — Claude uses "tools" same as OpenAI
# ==============================================================
TOOLS = [
    {
        "name": "add_expense",
        "description": "Add a new expense for the user",
        "input_schema": {
            "type": "object",
            "properties": {
                "date":        {"type": "string",  "description": "Date in YYYY-MM-DD format"},
                "amount":      {"type": "number",  "description": "Expense amount"},
                "category":    {"type": "string",  "description": "Category e.g. Food, Travel, Shopping"},
                "subcategory": {"type": "string",  "description": "Optional subcategory"},
                "note":        {"type": "string",  "description": "Optional note"}
            },
            "required": ["date", "amount", "category"]
        }
    },
    {
        "name": "list_expenses",
        "description": "List expenses within a date range",
        "input_schema": {
            "type": "object",
            "properties": {
                "start_date": {"type": "string", "description": "Start date YYYY-MM-DD"},
                "end_date":   {"type": "string", "description": "End date YYYY-MM-DD"}
            },
            "required": ["start_date", "end_date"]
        }
    },
    {
        "name": "summarize",
        "description": "Summarize expenses by category within a date range",
        "input_schema": {
            "type": "object",
            "properties": {
                "start_date": {"type": "string"},
                "end_date":   {"type": "string"},
                "category":   {"type": "string", "description": "Optional: filter by category"}
            },
            "required": ["start_date", "end_date"]
        }
    },
    {
        "name": "update_expense",
        "description": "Update an existing expense by ID",
        "input_schema": {
            "type": "object",
            "properties": {
                "expense_id":  {"type": "integer"},
                "date":        {"type": "string"},
                "amount":      {"type": "number"},
                "category":    {"type": "string"},
                "subcategory": {"type": "string"},
                "note":        {"type": "string"}
            },
            "required": ["expense_id"]
        }
    },
    {
        "name": "delete_expense",
        "description": "Delete an expense by ID",
        "input_schema": {
            "type": "object",
            "properties": {
                "expense_id": {"type": "integer"}
            },
            "required": ["expense_id"]
        }
    }
]

# ==============================================================
# Call the actual MCP server tool
# ==============================================================
def call_mcp_tool(tool_name: str, args: dict, mcp_token: str):
    payload = {"token": mcp_token, **args}
    resp = requests.post(f"{MCP_URL}/{tool_name}", json=payload)
    return resp.json()

# ==============================================================
# Main agent loop
# ==============================================================
def run_agent(user_message: str, mcp_token: str, history: list) -> dict:
    today = date.today().isoformat()

    system_prompt = f"""You are a smart expense tracking assistant.
Today's date is {today}.
When the user mentions relative dates like 'yesterday' or 'last week', calculate the exact date.
Always confirm what action you performed after calling a tool.
Be concise and friendly."""

    # Build messages in Anthropic format
    messages = history + [{"role": "user", "content": user_message}]

    tool_calls_made = []

    # Agentic loop — keep going until no more tool calls
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            system=system_prompt,
            tools=TOOLS,
            messages=messages
        )

        # Append assistant response to messages
        messages.append({"role": "assistant", "content": response.content})

        # Check if Claude wants to use a tool
        tool_use_blocks = [b for b in response.content if b.type == "tool_use"]

        if not tool_use_blocks:
            # Final text response — done
            text = next((b.text for b in response.content if b.type == "text"), "")
            return {
                "reply": text,
                "tool_calls": tool_calls_made
            }

        # Process each tool call and send results back
        tool_results = []
        for block in tool_use_blocks:
            result = call_mcp_tool(block.name, block.input, mcp_token)

            tool_calls_made.append({
                "tool": block.name,
                "args": block.input,
                "result": result
            })

            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(result)
            })

        # Feed tool results back to Claude
        messages.append({"role": "user", "content": tool_results})
