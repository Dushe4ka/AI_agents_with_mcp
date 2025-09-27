from src.api_llm import deep_openai_llm, deep_deepseek_llm
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

messages = [
    SystemMessage(content="Ты помощник по программированию"),
    HumanMessage(content="Объясни ООП в Python")
]

deepseek = deep_deepseek_llm()
openai = deep_openai_llm()

deepseek_response = deepseek.invoke(messages)

messages.append(deepseek_response)
messages.append(HumanMessage(content="Теперь покажи практический пример"))

openai_response = openai.invoke(messages)
print(f"Продолжение от GPT: {openai_response.content}")