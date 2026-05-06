from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi

prompt = PromptTemplate.from_template("请给出单词的反义词")
model = ChatTongyi(model="qwen3-max")
chain = prompt | model | model | model  # 返回的始终是RunnableSequence可以调用invoke与stream
chain.invoke()
chain.stream()
print(type(chain))

