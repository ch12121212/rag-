#LangChain 访问阿里云通义千问大模型
from langchain_community.llms.tongyi import Tongyi

model = Tongyi(model="qwen-max")

# 调用invoke方法
res = model.invoke(input="你是谁？")

print(res)