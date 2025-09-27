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


async def main(query: str, thread_id: str):
    agent = await create_agent()

    config = {"configurable": {"thread_id": thread_id}}

    # Дальше ваш код для использования агента
    print("Агент создан успешно!")
    # Простейший вызов
    result = await agent.ainvoke({"messages": [("user", query)]}, config=config)
    for message in result["messages"]:
        message.pretty_print()


if __name__ == "__main__":
    # Создаем уникальный ID для всей сессии нашего диалога
    conversation_id = str(uuid.uuid4())
    print(f"⚡ Мини-агент с памятью готов (ID диалога: {conversation_id}). Пустая строка -- выход.")

    try:
        while True:
            q = input("> ").strip()
            if not q:
                break
            asyncio.run(main(q, conversation_id)) # Передаем ID в функцию
    except (KeyboardInterrupt, EOFError):
        pass

