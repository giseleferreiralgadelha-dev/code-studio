import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "Code Studio",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "8000"))
)

@mcp.tool()
def status() -> str:
    return "Servidor MCP funcionando!"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
