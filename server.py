from mcp.server import Server
from mcp.server.stdio import stdio_server
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Read NASA API key from environment
NASA_API_KEY = os.getenv("NASA_API_KEY")

# Instantiate the MCP server with a name
server = Server("astro-mcp")

# Entry point
if __name__ == "__main__":
    import asyncio
    asyncio.run(stdio_server(server))