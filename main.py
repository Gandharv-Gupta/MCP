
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
    async with (
    
        MCPServerStreamableHttp(
        name="Simple MCP Server",
        params={
            "url": mcp_url
        },
        cache_tools_list=True
        ) as server1,

        #Adding 2nd mcp server
        MCPServerStreamableHttp(
        name="Testing to connect multiple MCP Servers to same agent",
        params={
            "url": "https://api.sondahub.com/mcp"
        },
        cache_tools_list=True
        ) as server2 ):

        print("\nConnected to MCP Server!")

        # 1. Discover available tools of mcp 1
        tools1 = await server1.list_tools()

        # 1. Discover available tools of mcp 2
        tools2 = await server2.list_tools()

        print("\nDiscovered Tools for MCP 1:")
        for tool in tools1:
            print(f"- {tool.name}: {tool.description}")

        print("\nDiscovered Tools for MCP 2:")
        for tool in tools2:
            print(f"- {tool.name}: {tool.description}")

        # 2. Discover available prompts for MCP1
        prompts1 = await server1.list_prompts()

        # 2. Discover available prompts for MCP2
        prompts2 = await server2.list_prompts()

        print("\nDiscovered Prompts for MCP 1:")
        for prompt in prompts1:
            print(prompt)

        print("\nDiscovered Prompts for MCP 2:")
        for prompt in prompts2:
            print(prompt)

        # 3. Retrieve MCP prompt
        prompt_result = await server1.get_prompt(
            "system_prompt"
        )

        prompt_instructions = prompt_result.messages[0].content.text

        # 4. Initialize OpenAI Agent
        agent = Agent(
            name="MCP Agent",
            instructions=prompt_instructions,
            mcp_servers=[server1, server2],
            model="gpt-4.1-mini",
            mcp_config={
                        "include_server_in_tool_names": True #Added only to void, 2 tools in diff mcps having same names
                        }
        )
# # TO connect multiple mcp servers:
# async with (
#     MCPServerStreamableHttp(
#         name="Simple MCP",
#         params={"url": "http://localhost:8000/mcp"}
#     ) as server1,

#     MCPServerStreamableHttp(
#         name="Weather MCP",
#         params={"url": "http://localhost:8001/mcp"}
#     ) as server2,

#     MCPServerStreamableHttp(
#         name="Database MCP",
#         params={"url": "http://localhost:8002/mcp"}
#     ) as server3
# ):

#     agent = Agent(
#         name="MCP Agent",
#         instructions=prompt_instructions,
#         mcp_servers=[server1, server2, server3],
#         model="gpt-4.1-mini"
#     )

#     result = await Runner.run(agent, user_input)

#     print(result.final_output)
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
