from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory  # 作用：创建一个带有历史记忆功能的runnable示例
from langchain_core.chat_history import InMemoryChatMessageHistory  # 作用：可以实现在内存中存储历史

model = ChatTongyi(model="qwen3-max")
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个助手，请记住用户的历史会话"),
    MessagesPlaceholder("history"),
    ("human", "请回答线面问题{input}")
])
str_out_parser = StrOutputParser()

base_chain = prompt | model | str_out_parser

store = {}  # 创建字典，用于存储会话历史  key为session_id，value为InMemoryChatMessageHistory实例


#  实现通过session_id获取InMemoryChatMessageHistory实例
def get_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()  # 如果没有历史记录创建 一个
    return store[session_id]


convert_to_runnable = RunnableWithMessageHistory(  # 创建一个带有历史记录功能的runnable实例
    base_chain,  # 原有链路
    get_history,  # 获取历史记录的函数
    input_messages_key="input",  # 输入消息的key
    history_messages_key="history",  # 历史消息的key
)

if __name__ == "__main__":
    # 固定格式 为当前会话设置session_id
    session_config = {
        "configurable": {
            "session_id": "session_id_1",
        }
    }
    res1 = convert_to_runnable.invoke({"input": "小名有2只，猫"},session_config)
    print(res1)
    res2 = convert_to_runnable.invoke({"input": "小名有1只，狗"},session_config)
    print(res2)
    res3 = convert_to_runnable.invoke({"input": "有几只宠物"},session_config)
    print(res3)
