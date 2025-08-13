#!/usr/bin/env python3
import asyncio
from mcp import types
from mcp.server import Server
from mcp.server.stdio import stdio_server

# Initialize the MCP server
server = Server("addition-server")

@server.list_tools()
async def list_tools() -> list[types.Tool]:
    """List available tools."""
    return [
        types.Tool(
            name="add_numbers",
            description="Add two numbers together",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "First number to add"},
                    "b": {"type": "number", "description": "Second number to add"}
                },
                "required": ["a", "b"]
            }
        ),
        types.Tool(
            name="add_multiple_numbers",
            description="Add multiple numbers together",
            inputSchema={
                "type": "object",
                "properties": {
                    "numbers": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "Array of numbers to add together"
                    }
                },
                "required": ["numbers"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    """Handle tool calls."""
    
    if name == "add_numbers":
        # Extract arguments
        a = arguments.get("a")
        b = arguments.get("b")
        
        # Validate arguments
        if a is None or b is None:
            return [types.TextContent(
                type="text",
                text="Error: Both 'a' and 'b' parameters are required"
            )]
        
        try:
            result = float(a) + float(b)
            return [types.TextContent(
                type="text",
                text=f"The sum of {a} and {b} is {result}"
            )]
        except (ValueError, TypeError):
            return [types.TextContent(
                type="text",
                text="Error: Invalid number format"
            )]
    
    elif name == "add_multiple_numbers":
        # Extract arguments
        numbers = arguments.get("numbers", [])
        
        # Validate arguments
        if not numbers:
            return [types.TextContent(
                type="text",
                text="Error: Please provide an array of numbers to add"
            )]
        
        try:
            # Convert all to float and sum
            float_numbers = [float(n) for n in numbers]
            result = sum(float_numbers)
            numbers_str = " + ".join(str(n) for n in float_numbers)
            return [types.TextContent(
                type="text",
                text=f"The sum of {numbers_str} is {result}"
            )]
        except (ValueError, TypeError):
            return [types.TextContent(
                type="text",
                text="Error: All values must be valid numbers"
            )]
    
    else:
        return [types.TextContent(
            type="text",
            text=f"Error: Unknown tool '{name}'"
        )]

async def main():
    """Run the server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main())