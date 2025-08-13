#!/usr/bin/env python3
import asyncio
from math_server import main as run_math_server

def main():
    print("Starting unified Math MCP Server...")
    print("This server provides addition, subtraction, and multiplication operations.")
    asyncio.run(run_math_server())

if __name__ == "__main__":
    main()
