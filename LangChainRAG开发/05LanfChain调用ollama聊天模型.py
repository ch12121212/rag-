
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage,AIMessage,SystemMessage

model = ChatOllama(model="qwen3-max")

messages = [

    HumanMessage(content="写一首诗")

]

res = model.stream(messages)

for chunk in res:
    print(chunk.content,
          end="",  # 每一段以空行结束，并刷新输出
          flush=True  # 立刻刷新输出
          )