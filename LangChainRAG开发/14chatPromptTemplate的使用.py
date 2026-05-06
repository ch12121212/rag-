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

res1 = chat_template.invoke({"chat_history": chat_history}).to_string()

model = ChatTongyi(model="qwen3-max")
res2 = model.invoke(res1)
print(res2.content,type(res2))
