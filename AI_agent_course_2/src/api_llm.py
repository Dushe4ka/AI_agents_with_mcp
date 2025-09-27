import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_deepseek import ChatDeepSeek
from langchain_openai import ChatOpenAI

load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def base_deepseek_llm():
    llm = init_chat_model(model="deepseek-chat", api_key=DEEPSEEK_API_KEY)
    return llm

def deep_deepseek_llm():
    llm = ChatDeepSeek(
        model="deepseek-chat", 
        api_key=DEEPSEEK_API_KEY,
        temperature=0.7,
        max_tokens=2000,
        streaming=True
    )
    return llm

def deep_openai_llm():
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        api_key=OPENAI_API_KEY,
        temperature=0.7,
        max_tokens=2000,
        streaming=True
    )
    return llm