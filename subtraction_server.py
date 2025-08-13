import asyncio 
from mcp import types
from mcp.server import Server
from mcp.server.stdio import stdio_server

server = Server("subtraction-server")

@server.list_tools()
async def list_tools() -> list[types.Tool]:
    """List available tools."""
    return [
        types.Tool(
            name ="subtract_numbers",
            description="Subtract two numbers",
            inputSchema={
                "type":"object",
                "properties":{
                    "a":{"type":"number", "description":"First number to subtract"},
                    "b":{"type":"number", "description":"Second number to subtract"}
                },
                "required":["a", "b"]
            }
        ),
        types.Tool(
            name="subtract_multiple_numbers",
            description="Subtract multiple numbers from the first number",
            inputSchema={
                "type":"object",
                "properties":{
                    "numbers":{
                        "type":"array",
                        "items":{"type":"number"},
                        "description":"Array of numbers to subtract from the first number"
                    }
                },
                "required":["numbers"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    """Handle tool calls."""
    
    if name == "subtract_numbers":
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
            result = float(a) - float(b)
            return [types.TextContent(
                type="text",
                text=f"The result of subtracting {b} from {a} is {result}"
            )]
        except ValueError:
            return [types.TextContent(
                type="text",
                text="Error: Invalid number format"
            )]

    elif name == "subtract_multiple_numbers":
        # Extract arguments
        numbers = arguments.get("numbers")
        
        # Validate arguments
        if not isinstance(numbers, list) or len(numbers) < 2:
            return [types.TextContent(
                type="text",
                text="Error: 'numbers' must be an array with at least two elements"
            )]
        
        try:
            result = numbers[0] - sum(numbers[1:])
            return [types.TextContent(
                type="text",
                text=f"The result of subtracting the numbers {numbers[1:]} from {numbers[0]} is {result}"
            )]
        except (ValueError, TypeError):
            return [types.TextContent(
                type="text",
                text="Error: Invalid number format in the array"
            )]