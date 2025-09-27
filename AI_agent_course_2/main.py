from conf_messages import messages
from api_llm import deep

result = deep.invoke(messages)
print(result.content)