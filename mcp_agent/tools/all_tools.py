from .mcp_tools import get_mcp_tools
from .custom_tools import custom_tools
import asyncio


async def get_all_tools():
    c_tools = custom_tools
    mcp_tools = await get_mcp_tools()

    return c_tools + mcp_tools


async def main():
    all_tools = await get_all_tools()
    print(all_tools)


# Запуск асинхронной функции
if __name__ == "__main__":
    asyncio.run(main())
