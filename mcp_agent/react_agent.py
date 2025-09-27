from mcp_agent.tools.all_tools import get_all_tools
import asyncio
from langgraph.prebuilt import create_react_agent
from langchain_deepseek import ChatDeepSeek
from mcp_agent.config import API_DEEPSEEK
from langgraph.checkpoint.memory import MemorySaver
import uuid


memory = MemorySaver()


async def create_agent():
    # Получаем инструменты асинхронно
    all_tools = await get_all_tools()

    # Создаем агента
    agent = create_react_agent(
        model=ChatDeepSeek(model="deepseek-chat", api_key=API_DEEPSEEK),
        tools=all_tools,
        checkpointer=memory,
        prompt="Ты дружелюбный ассистент, который может генерировать фейковых пользователей, \
выполнять вычисления и делиться интересными фактами.",
    )
    return agent


async def main():
    agent = await create_agent()

    # Дальше ваш код для использования агента
    print("Агент создан успешно!")
    # Простейший вызов
    result = await agent.ainvoke({"messages": [{"role": "user", "content": "создай на рабочем столе моего компьютера файл test.txt"}]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
