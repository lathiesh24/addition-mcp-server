#!/usr/bin/env python3
import asyncio
from mcp import types
from mcp.server import Server
from mcp.server.stdio import stdio_server

# Initialize the MCP server
server = Server("math-server")

def create_binary_tool(name: str, description: str, operation: str) -> types.Tool:
    """Create a tool for binary operations (two numbers)."""
    return types.Tool(
        name=name,
        description=description,
        inputSchema={
            "type": "object",
            "properties": {
                "a": {"type": "number", "description": "First number"},
                "b": {"type": "number", "description": "Second number"}
            },
            "required": ["a", "b"]
        }
    )

def create_multiple_tool(name: str, description: str) -> types.Tool:
    """Create a tool for operations with multiple numbers."""
    return types.Tool(
        name=name,
        description=description,
        inputSchema={
            "type": "object",
            "properties": {
                "numbers": {
                    "type": "array",
                    "items": {"type": "number"},
                    "description": "Array of numbers"
                }
            },
            "required": ["numbers"]
        }
    )

@server.list_tools()
async def list_tools() -> list[types.Tool]:
    """List available tools."""
    return [
        # Addition tools
        create_binary_tool("add_numbers", "Add two numbers together", "add"),
        create_multiple_tool("add_multiple_numbers", "Add multiple numbers together"),
        
        # Subtraction tools
        create_binary_tool("subtract_numbers", "Subtract two numbers", "subtract"),
        create_multiple_tool("subtract_multiple_numbers", "Subtract multiple numbers from the first number"),
        
        # Multiplication tools
        create_binary_tool("multiply_numbers", "Multiply two numbers together", "multiply"),
        create_multiple_tool("multiply_multiple_numbers", "Multiply multiple numbers together"),
    ]

def validate_binary_args(arguments: dict) -> tuple[float, float] | str:
    """Validate binary operation arguments."""
    a = arguments.get("a")
    b = arguments.get("b")
    
    if a is None or b is None:
        return "Error: Both 'a' and 'b' parameters are required"
    
    try:
        return float(a), float(b)
    except (ValueError, TypeError):
        return "Error: Invalid number format"

def validate_multiple_args(arguments: dict, min_count: int = 1) -> list[float] | str:
    """Validate multiple numbers arguments."""
    numbers = arguments.get("numbers", [])
    
    if not isinstance(numbers, list) or len(numbers) < min_count:
        return f"Error: 'numbers' must be an array with at least {min_count} element(s)"
    
    try:
        return [float(n) for n in numbers]
    except (ValueError, TypeError):
        return "Error: All values must be valid numbers"

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    """Handle tool calls."""
    
    # Addition operations
    if name == "add_numbers":
        result = validate_binary_args(arguments)
        if isinstance(result, str):
            return [types.TextContent(type="text", text=result)]
        
        a, b = result
        sum_result = a + b
        return [types.TextContent(
            type="text",
            text=f"The sum of {a} and {b} is {sum_result}"
        )]
    
    elif name == "add_multiple_numbers":
        result = validate_multiple_args(arguments)
        if isinstance(result, str):
            return [types.TextContent(type="text", text=result)]
        
        sum_result = sum(result)
        numbers_str = " + ".join(str(n) for n in result)
        return [types.TextContent(
            type="text",
            text=f"The sum of {numbers_str} is {sum_result}"
        )]
    
    # Subtraction operations
    elif name == "subtract_numbers":
        result = validate_binary_args(arguments)
        if isinstance(result, str):
            return [types.TextContent(type="text", text=result)]
        
        a, b = result
        diff_result = a - b
        return [types.TextContent(
            type="text",
            text=f"The result of subtracting {b} from {a} is {diff_result}"
        )]
    
    elif name == "subtract_multiple_numbers":
        result = validate_multiple_args(arguments, min_count=2)
        if isinstance(result, str):
            return [types.TextContent(type="text", text=result)]
        
        diff_result = result[0] - sum(result[1:])
        return [types.TextContent(
            type="text",
            text=f"The result of subtracting the numbers {result[1:]} from {result[0]} is {diff_result}"
        )]
    
    # Multiplication operations
    elif name == "multiply_numbers":
        result = validate_binary_args(arguments)
        if isinstance(result, str):
            return [types.TextContent(type="text", text=result)]
        
        a, b = result
        product_result = a * b
        return [types.TextContent(
            type="text",
            text=f"The result of multiplying {a} and {b} is {product_result}"
        )]
    
    elif name == "multiply_multiple_numbers":
        result = validate_multiple_args(arguments, min_count=2)
        if isinstance(result, str):
            return [types.TextContent(type="text", text=result)]
        
        product_result = 1
        for number in result:
            product_result *= number
        return [types.TextContent(
            type="text",
            text=f"The result of multiplying the numbers is {product_result}"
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