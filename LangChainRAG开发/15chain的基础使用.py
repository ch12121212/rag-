from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi

chat_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个诗人"),
        MessagesPlaceholder("chat_history"),
        ("human", "给我做一首诗"),
    ]
)

chat_history = [
    ("human", "写一首关于劳动的诗"),
    ("ai", "锄禾日当午，汗滴禾下土"),
    ("human", "写一首关于机器的诗"),
    ("ai", "行者，何在？"),
]
# 正常方法
# res1 = chat_template.invoke({"chat_history": chat_history})
# model = ChatTongyi(model="qwen3-max")
# res2 = model.invoke(res1)
# print(res2.content,type(res2))

# 用chain链使用
model = ChatTongyi(model="qwen3-max")
chain = chat_template | model  # 上一个组件的输出作为下一个组件的输入
# 也可以使用stream流试输出
# res = chain.stream(input={"chat_history": chat_history})
res = chain.invoke(input={"chat_history": chat_history})
print(res.content,type(res))