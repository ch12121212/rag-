from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.runnables import RunnableLambda
from langchain_core.runnables import RunnablePassthrough


model = ChatTongyi(model="qwen-plus")
vector_store = InMemoryVectorStore(embedding=DashScopeEmbeddings())
parser = StrOutputParser()
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "以我参考资料为主回答下面问题，参考资料{content}"),
        ("human", "用户提问{question}"),
    ]
)
#  add_text 添加一个List[str]
vector_store.add_texts(["减肥是少吃多练", "减肥是控制饮食", "减肥是运动", "跑步有健康"])
question = "[如何减肥]"


def print_prompt1(prompt1):
    print("=" * 20)
    print(prompt1.to_string())
    print("=" * 20)
    return prompt1


print_prompt = RunnableLambda(print_prompt1)

retriever = vector_store.as_retriever(search_kwargs={"k": 2})  # 返回最相似的2个向量


def switch(docs):
    if not docs:
        return "没有找到匹配的参考资料"

    result = "["
    for i in docs:
        result += i.page_content  # 获取向量内容
    result += "]"
    return result


switch1 = RunnableLambda(switch)


chain = (
    {"question": RunnablePassthrough(), "content": retriever | switch1}
    | prompt_template
    | print_prompt
    | model
    | parser
)

res2 = chain.invoke(question)
print(res2)