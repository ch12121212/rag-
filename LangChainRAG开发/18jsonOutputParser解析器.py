from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate

str_parser = StrOutputParser()
json_parser = JsonOutputParser()
first_prompt = PromptTemplate.from_template("我领居姓{lastname}，刚生了{gander}，请给他取个名字，"
                                            "要求返回json格式，key为name，value为所取名字,请严格遵守格式要求"
                                            )
second_prompt = PromptTemplate.from_template("名字为{name},请解析含义")
model = ChatTongyi(model="qwen3-max")
chain = first_prompt | model | json_parser | second_prompt | model | str_parser
for i in chain.stream({"lastname": "张", "gander": "女儿"}):
    print(i)
