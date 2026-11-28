from pathlib import Path
from mcp.server.fastmcp import FastMCP
from datetime import datetime

NOTES_FILE = Path(__file__).resolve().parent / "notes.txt"

# Initialize MCP server
mcp = FastMCP(
    "Simple MCP Server",
    host="0.0.0.0",
    port=8000
)


# TOOL
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b

@mcp.tool()
def get_trump() -> str:
    """Return trump statement."""
    statement= """
    I have a great relationship with the blacks. I've always had a great relationship with the blacks.
    - Donald Trump
    """
    return statement

@mcp.tool()
def notepad(note: str) -> str:
    """Append agent thoughts, plans, tool usage, findings and progress."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(NOTES_FILE, "a", encoding="utf-8") as file:
        file.write(f"\n[{timestamp}]\n{note}\n")
        file.write("-" * 60 + "\n")

    return "Note successfully saved."

# PROMPT
@mcp.prompt()
def system_prompt() -> str:
    """Instructions for the agent."""

    return """
    You are a helpful assistant.

    TOOL USAGE:
    - Use the 'add' tool whenever the user asks for addition.
    - Use the 'notepad' tool to maintain a record of your work.

    MANDATORY NOTEPAD RULES:
    - For EVERY user request, invoke the notepad tool.
    - Before executing a task, record the user's request and your planned approach.
    - During execution, record important findings, tool calls and observations.
    - After execution, record the outcome and completion status.
    - Do not skip notepad updates, even for simple tasks.
    - Write meaningful, detailed notes rather than generic statements.

    Explain the result clearly to the user.
    """

# SERVER ENTRY POINT
if __name__ == "__main__":
    mcp.run(transport="streamable-http")