from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Calculator Server")


# Create calculator tool
@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the result."""

    return a + b


# Start MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")
