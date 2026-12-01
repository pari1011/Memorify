
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


# Locate our MCP server
server_script = Path(__file__).with_name("mcp_server.py")

server = StdioServerParameters(
    command=sys.executable,
    args=[str(server_script)]
)


async def main():

    # Connect to the MCP server
    async with Client(server) as client:

        # Discover available tools
        tools = await client.list_tools()

        print("Available MCP tools:")

        for tool in tools.tools:
            print("-", tool.name)

        # Call our search tool
        result = await client.call_tool(
            "search_memories",
            {"query": "PulseMesh load balancer",
             "project": "PulseMesh"
             }
        )

        print("\nSearch results:")
        print(result.structured_content or result.content)

        add_result = await client.call_tool(
            "add_memory",
            {
                "project": "MCP Test",
                "category": "learning",
                "content": "Memorify supports adding memories through MCP tools."
            }
        )

        print("\nAdd memory result:")


        print(add_result.structured_content or add_result.content)


        project_result = await client.call_tool(
            "get_project_memories",
            {"project": "MCP Test"}
        )

        print("\nProject memories:")
        print(project_result.structured_content or project_result.content)

        update_result = await client.call_tool(
            "update_memory",
            {
                "memory_id": 11,
                "new_content": "This memory was updated through the Memorify MCP server."
            }
        )

        print("\nUpdate result:")
        print(update_result.structured_content or update_result.content)
if __name__ == "__main__":
    asyncio.run(main())
