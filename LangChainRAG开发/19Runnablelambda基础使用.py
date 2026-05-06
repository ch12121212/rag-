from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

model = ChatTongyi(model="qwen3-max")
str_parser = StrOutputParser()
json_parser = JsonOutputParser()
first_prompt = PromptTemplate.from_template("我领居姓{lastname}，刚生了{gander}，请给他取个名字，要求只返回名字")
second_prompt = PromptTemplate.from_template("名字为{name},请解析含义")
my_func = RunnableLambda(lambda ai_msg: {"name": ai_msg.content})
chain = first_prompt | model | my_func | second_prompt | model | str_parser
for i in chain.stream({"lastname": "张", "gander": "女儿"}):
    print(i)