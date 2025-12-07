#!/usr/bin/env python3

from mcp.server.fastmcp import FastMCP

# Create an MCP server instance
mcp = FastMCP("hello-world-mcp")


@mcp.tool()
def hello(name: str) -> str:
    """
    Say hello to the user by name.
    """
    return f"Hello, {name}! This response is coming from your hello-world MCP server."


if __name__ == "__main__":
    # Run over stdio so LM Studio can talk to it
    mcp.run(transport="stdio")

