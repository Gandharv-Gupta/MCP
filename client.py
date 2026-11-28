
from contextlib import AsyncExitStack

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


class MCPClient:

    def __init__(self, server_url: str):
        self.server_url = server_url
        self.session = None
        self.exit_stack = AsyncExitStack()

    async def connect(self):
        """Connect to the MCP server."""

        read_stream, write_stream, _ = await self.exit_stack.enter_async_context(
            streamablehttp_client(self.server_url)
        )

        self.session = await self.exit_stack.enter_async_context(
            ClientSession(read_stream, write_stream)
        )

        await self.session.initialize()

        print(f"Connected to MCP server: {self.server_url}")

    async def list_tools(self):
        """Discover available tools."""
        result = await self.session.list_tools()
        return result.tools

    async def list_prompts(self):
        """Discover available prompts."""
        result = await self.session.list_prompts()
        return result.prompts

    async def call_tool(self, name: str, arguments: dict):
        """Execute an MCP tool."""
        return await self.session.call_tool(name, arguments)

    async def get_prompt(self, name: str, arguments: dict = None):
        """Retrieve an MCP prompt."""
        return await self.session.get_prompt(name, arguments or {})

    async def disconnect(self):
        """Close the connection."""
        await self.exit_stack.aclose()
        print("Disconnected from MCP server.")
