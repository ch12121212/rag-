from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
from langchain_community.llms.tongyi import Tongyi

example_prompt = PromptTemplate.from_template("单词：{word}，反义词：{antonym}")
examples_date = [   # 示例数据 要求list内套字典
    {"word": "前", "antonym": "后"},
    {"word": "上", "antonym": "下"},
]
few_shot_template = FewShotPromptTemplate(
    example_prompt=example_prompt,  # 示例数据模板
    examples=examples_date,  # 示例数据
    prefix="请给出单词的反义词",  # 前缀
    suffix="单词：{input_word}，反义词：",  # 后缀
    input_variables=["input_word"]  # 输入变量
)
prompt_text = few_shot_template.invoke(input={"input_word": "左"}).to_string() # 调用tostring()方法作用转化为字符串
print(prompt_text)

model = Tongyi(model="qwen-max")
res = model.invoke(prompt_text)
print(res)