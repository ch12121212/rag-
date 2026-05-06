from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

Prompt_Template = PromptTemplate.from_template(
    "隔壁姓{lastname}，刚生了{gander}，你帮我起个名字，简单回答"
)

# Prompt_text = Prompt_Template.format(lastname="王", gander="小妹")

# model = Tongyi(model="qwen-max")
#
# res = model.invoke(Prompt_text)
#
# print(res)

model = Tongyi(model="qwen-max")

chain = Prompt_Template | model  # 构建执行链

res = chain.invoke(input={"lastname": "王", "gander": "小妹"})

print(res)
