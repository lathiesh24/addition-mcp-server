import asyncio
from mcp import types
from mcp.server import Server
from mcp.server.stdio import stdio_server

server = Server("multiplication-server")

@server.list_tools()
async def list_tools() -> list[types.Tool]:
    """List available tools."""
    return [
        types.Tool(
            name="multiply_numbers",
            description="Multiply two numbers together",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "First number to multiply"},
                    "b": {"type": "number", "description": "Second number to multiply"}
                },
                "required": ["a", "b"]
            }
        ),
        types.Tool(
            name="multiply_multiple_numbers",
            description="Multiply multiple numbers together",
            inputSchema={
                "type": "object",
                "properties": {
                    "numbers": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "Array of numbers to multiply together"
                    }
                },
                "required": ["numbers"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    """Handle tool calls."""
    
    if name == "multiply_numbers":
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
            result = float(a) * float(b)
            return [types.TextContent(
                type="text",
                text=f"The result of multiplying {a} and {b} is {result}"
            )]
        except ValueError:
            return [types.TextContent(
                type="text",
                text="Error: Invalid number format"
            )]
    
    elif name == "multiply_multiple_numbers":
        # Extract arguments
        numbers = arguments.get("numbers")
        
        # Validate arguments
        if not isinstance(numbers, list) or len(numbers) < 2:
            return [types.TextContent(
                type="text",
                text="Error: 'numbers' must be an array with at least two elements"
            )]
        
        try:
            result = 1
            for number in numbers:
                result *= float(number)
            return [types.TextContent(
                type="text",
                text=f"The result of multiplying the numbers is {result}"
            )]
        except ValueError:
            return [types.TextContent(
                type="text",
                text="Error: Invalid number format in the array"
            )]
    
    else:
        return [types.TextContent(
            type="text",
            text=f"Error: Unknown tool '{name}'"
        )]