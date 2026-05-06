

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
        {"role": "system", "content": "你是ai助理，回答简介"},
        {"role": "user", "content": "小明有两条狗"},
        {"role": "assistant", "content": "好的"},
        {"role": "user", "content": "小明有三只猫咪"},
        {"role": "assistant", "content": "好的"},
        {"role": "user", "content": "小明有几只宠物"}
    ],
    stream=True   #添加流式输出
)

# 获取结果
#print(response.choices[0].message.content)
for chunk in response:
    print(chunk.choices[0].delta.content,
          end="",  # 每一段以空行结束，并刷新输出
          flush=True  # 立刻刷新输出
          )