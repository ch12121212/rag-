
from langchain_community.llms.tongyi import Tongyi

model = Tongyi(model="qwen-max")

res = model.stream(input="你是谁？")

for chunk in res:
    print(chunk,
          end="",  # 每一段以空行结束，并刷新输出
          flush=True  # 立刻刷新输出
          )


#
# from langchain_ollama import OllamaLLM
#
# model = OllamaLLM(model="qwen3:4b")
#
# res = model.stream(input="你是谁？")
#
# for chunk in res:
#     print(chunk,
#           end="",  # 每一段以空行结束，并刷新输出
#           flush=True  # 立刻刷新输出
#           )
