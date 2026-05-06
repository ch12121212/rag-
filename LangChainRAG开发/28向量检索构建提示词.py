from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.runnables import RunnableLambda

model = ChatTongyi(model="qwen-plus")
vector_store = InMemoryVectorStore(embedding=DashScopeEmbeddings())
parser = StrOutputParser()
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "以我参考资料为主回答下面问题，参考资料{content}"),
        ("human", "用户提问{question}"),
    ]
)
#  add_text 添加一个List[str]
store = vector_store.add_texts(["减肥是少吃多练", "减肥是控制饮食", "减肥是运动", "跑步有健康"])
question = "[如何减肥]"

res1 = vector_store.similarity_search(
    question,  # 输入向量
    k=2  # 返回最相似的2个向量
)

result = "["
for i in res1:
    result += i.page_content  # 获取向量内容
result += "]"


def print_prompt1(prompt):
    print("=" * 20)
    print(prompt.to_string())
    print("=" * 20)
    return prompt


print_prompt = RunnableLambda(print_prompt1)

chain = prompt | print_prompt | model | parser

res2 = chain.invoke({"question": question, "content": result})
print(res2)
