from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.messages import HumanMessage,AIMessage,SystemMessage

model = ChatTongyi(model="qwen3-max")

messages = [

    {"system": "你是谁？"},
    {"ai": "我是谁？"},
    {"human": "你是谁？"},

]

res = model.stream(messages)

for chunk in res:
    print(chunk.content,
          end="",  # 每一段以空行结束，并刷新输出
          flush=True  # 立刻刷新输出
          )