
import asyncio
from dotenv import load_dotenv
import os

from agents import Agent, Runner, set_default_openai_key
from agents.mcp import MCPServerStreamableHttp


load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
set_default_openai_key(api_key)

mcp_url=str(os.getenv("MCP_URL"))

async def main():

    # Connect to MCP Server
    async with MCPServerStreamableHttp(
        name="Simple MCP Server",
        params={
            "url": mcp_url
        },
        cache_tools_list=True
    ) as server:

        print("\nConnected to MCP Server!")

        # 1. Discover available tools
        tools = await server.list_tools()

        print("\nDiscovered Tools:")
        for tool in tools:
            print(f"- {tool.name}: {tool.description}")

        # 2. Discover available prompts
        prompts = await server.list_prompts()

        print("\nDiscovered Prompts:")
        for prompt in prompts:
            print(prompt)

        # 3. Retrieve MCP prompt
        prompt_result = await server.get_prompt(
            "calculation_prompt"
        )

        prompt_instructions = prompt_result.messages[0].content.text

        # 4. Initialize OpenAI Agent
        agent = Agent(
            name="MCP Agent",
            instructions=prompt_instructions,
            mcp_servers=[server],
            model="gpt-4.1-mini"
        )

        print("\nAgent initialized!")

        # 5. Run Agent
        while True:

            user_input = input("\nYou: ")

            if user_input.lower() in ["exit", "quit"]:
                break

            result = await Runner.run(
                agent,
                user_input
            )

            print("\nAgent:", result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
