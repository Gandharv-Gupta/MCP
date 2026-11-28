from mcp.server.fastmcp import FastMCP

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


# PROMPT
@mcp.prompt()
def calculation_prompt() -> str:
    """Guide the agent when performing calculations."""
    return """
    You are a helpful mathematical assistant.

    Use the available 'add' tool whenever the user
    asks you to add two numbers.

    Explain the result clearly.
    """


# SERVER ENTRY POINT
if __name__ == "__main__":
    mcp.run(transport="streamable-http")