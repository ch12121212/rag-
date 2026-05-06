
from openai import OpenAI
#1 创建client对象，openai类对象
client = OpenAI(
    #api_key="sk-xxx",  # 如果没有配置环境变量，请用阿里云百炼API Key替换, 环境配置过了
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

# 调用模型
response = client.chat.completions.create(
    model="qwen3-max",
    messages=[
        {"role": "system", "content": "你是python专家，不说废话"},
        {"role":"assistant", "content": "我是专家你问神魔"},
        {"role": "user", "content": "输出1-10的数字，用python"},
    ],
)

# 获取结果
print(response.choices[0].message.content)