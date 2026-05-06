from openai import OpenAI


client = OpenAI(
    #api_key="sk-xxx",  # 如果没有配置环境变量，请用阿里云百炼API Key替换, 环境配置过了
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)
example_data = {#示例数据
    '新闻': '《中国》',
    '电影': '《唐顿庄园》',
    '歌曲': '《I Love You 3000》',
    '游戏': '《《英雄联盟》》',
}
example_type = [
    '电影'
    '游戏'
    '歌曲'
    '新闻'
]
question=[
     '《中国》',
     '《唐顿庄园》',
     '《I Love You 3000》',
     '《《英雄联盟》》'
]

messages = [
    {"role": "system", "content": "你是一个智能助手，请根据用户输入的提示，给出一个最合适的答案。"},
]


for key, value in example_data.items():#遍历示例数据
    messages.append({"role": "user", "content": value}),
    messages.append({"role": "assistant", "content": key})

for q in question:
    response = client.chat.completions.create(
        model="qwen3-max",
        messages=messages + [{"role": "user", "content": f"按照提示，请给出一个最合适的答案：[{q}]"}],
        stream=True
    )

    for chunk in response:
        print(chunk.choices[0].delta.content,
              end="",
              flush=True
      )