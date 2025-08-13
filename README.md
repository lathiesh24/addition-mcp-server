# Unified Math MCP Server

A unified Model Context Protocol (MCP) server that provides mathematical operations including addition, subtraction, and multiplication.

## Features

This server consolidates three separate MCP servers into one, significantly reducing code duplication while providing all the same functionality:

### Available Tools

#### Addition Operations
- `add_numbers` - Add two numbers together
- `add_multiple_numbers` - Add multiple numbers together

#### Subtraction Operations  
- `subtract_numbers` - Subtract two numbers
- `subtract_multiple_numbers` - Subtract multiple numbers from the first number

#### Multiplication Operations
- `multiply_numbers` - Multiply two numbers together
- `multiply_multiple_numbers` - Multiply multiple numbers together

## Usage

### Running the Server

```bash
python main.py
```

Or directly:

```bash
python math_server.py
```

### Tool Parameters

#### Binary Operations (add_numbers, subtract_numbers, multiply_numbers)
```json
{
  "a": 10,
  "b": 5
}
```

#### Multiple Numbers Operations
```json
{
  "numbers": [10, 5, 3, 2]
}
```

## Code Reduction Benefits

The unified server reduces code duplication by:

1. **Shared Tool Creation**: Helper functions `create_binary_tool()` and `create_multiple_tool()` eliminate repetitive tool definition code
2. **Shared Validation**: `validate_binary_args()` and `validate_multiple_args()` functions handle all input validation
3. **Unified Error Handling**: Consistent error messages and validation across all operations
4. **Single Server Instance**: One server handles all mathematical operations instead of three separate servers

### Line Count Comparison

- **Original**: 3 separate files with ~300 total lines
- **Unified**: 1 file with ~150 lines
- **Reduction**: ~50% less code while maintaining all functionality

## Dependencies

- `mcp` - Model Context Protocol library
- Python 3.7+

## Installation

```bash
pip install -r requirements.txt
```

Or using uv:

```bash
uv sync
```
