from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.output_parsers import StrOutputParser

template = PromptTemplate.from_template("你叫什么名字？{name}")
model = ChatTongyi(model="qwen3-max")
# chain = template | model | model
# res = chain.invoke({"name": "张三"})
# print(res.content)

parser = StrOutputParser()  # 字符串输出解析器
chain = template | model | parser | model
res = chain.invoke({"name": "张三"})
print(res.content)