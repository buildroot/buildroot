import asyncio

from mcp import Client
from mcp.server import MCPServer


server = MCPServer("Buildroot")


@server.tool()
def add(a: int, b: int) -> int:
    return a + b


async def main():
    async with Client(server) as client:
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert result.structured_content == {"result": 5}


asyncio.run(main())
