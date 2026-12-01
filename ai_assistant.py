
import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
from mcp import Client, StdioServerParameters


load_dotenv()


# Gemini client
gemini = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


# Memorify MCP server configuration
server_script = Path(__file__).with_name("mcp_server.py")

server = StdioServerParameters(
    command=sys.executable,
    args=[str(server_script)]
)


async def main():

    async with Client(server) as mcp_client:

        # Discover MCP tools
        tools_result = await mcp_client.list_tools()

        print("\nTools discovered by AI assistant:\n")

        gemini_functions = []

        for tool in tools_result.tools:

            print("Name:", tool.name)
            print("Description:", tool.description)
            print("Input schema:", tool.input_schema)
            print("-" * 60)

            function = types.FunctionDeclaration(
                name=tool.name,
                description=tool.description,
                parameters_json_schema=tool.input_schema
            )

            gemini_functions.append(function)

        gemini_tool = types.Tool(
            function_declarations=gemini_functions
        )

        # User's question
        user_prompt = (
            "What load balancing algorithms did I implement in "
            "PulseMesh? Use my stored memories to answer."
        )

        # Maintain conversation history
        conversation_history = [user_prompt]

        # Initial Gemini request
        response = gemini.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=conversation_history,
            config=types.GenerateContentConfig(
                tools=[gemini_tool]
            )
        )

        # Allow multiple rounds of tool calls
        max_rounds = 8
        round_number = 0

        while response.function_calls and round_number < max_rounds:

            round_number += 1

            print(f"\n--- Tool call round {round_number} ---")

            # Preserve Gemini's original response and thought signature
            conversation_history.append(
                response.candidates[0].content
            )

            function_response_parts = []

            # Execute all requested tools
            for function_call in response.function_calls:

                print("\nGemini requested:", function_call.name)
                print("Arguments:", function_call.args)

                result = await mcp_client.call_tool(
                    function_call.name,
                    function_call.args
                )

                # Get structured result
                tool_result = result.structured_content

                if tool_result is None:
                    tool_result = {
                        "content": [
                            item.text
                            for item in result.content
                            if hasattr(item, "text")
                        ]
                    }

                print("\nMCP result:")
                print(tool_result)

                # Convert result into Gemini function response
                function_response_part = types.Part.from_function_response(
                    name=function_call.name,
                    response=tool_result
                )

                function_response_parts.append(
                    function_response_part
                )

            # Add tool results to conversation history
            conversation_history.append(
                types.Content(
                    role="user",
                    parts=function_response_parts
                )
            )

            # Ask Gemini what to do next
            response = gemini.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=conversation_history,
                config=types.GenerateContentConfig(
                    tools=[gemini_tool]
                )
            )

        if response.function_calls:
            print("\nMaximum tool-call rounds reached.")
            print("Remaining tool calls:", response.function_calls)

        else:
            print("\nFinal answer from Gemini:")
            print(response.text)


if __name__ == "__main__":
    asyncio.run(main())
