from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import FewShotPromptTemplate

template = PromptTemplate.from_template("隔壁姓{lastname}，刚生了{gander}，你帮我起个名字，简单回答")
res1 = template.format(lastname="王", gander="男")  # 格式化format解析占位符  内部传入参数
print(res1, type(res1))  # 王刚生了男，你帮我起个名字，简单回答 返回格式：字符串

res2 = template.invoke({"lastname": "王", "gander": "男"})  # invoke解析占位符 内部传入字典
print(res2, type(res2)) #返回格式：prompt-value对象