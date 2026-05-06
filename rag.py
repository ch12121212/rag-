
import config_data as config
from file_histroy_store import get_history
from vector_stores import VectorStoresService
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_core.runnables import RunnableLambda


def print_prompt(prompt):
    print("=" * 20)
    print(prompt.to_string())
    print("=" * 20)
    return prompt


class RagService(object):
    def __init__(self):
        self.vector_service = VectorStoresService(
            embedding=DashScopeEmbeddings(model=config.embedding_model))
        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                ("system", "以我提供的资料为主回答问题，提供资料为{content}"),
                ("system", "历史会话如下"),
                MessagesPlaceholder("history"),
                ("human", "问题为{question}"),
            ]
        )
        self.model = ChatTongyi(model=config.model, streaming=True)
        self.chain = self.get_chain()

    def get_chain(self):

        def format_docs(docs):
            if not docs:
                return "无相关参考资料"
            result = " "
            for i in docs:
                result += i.page_content
            result += " "
            return result

        def format_retriever(value: dict):
            return value["question"]

        def format_prompt(value:  dict):
            new_value = {"question": value["question"]["question"], "history": value["question"]["history"],
                         "content": value["content"]}
            return new_value

        retriever = self.vector_service.get_retriever()
        chain = ({
                    "question": RunnablePassthrough(),
                    "content": RunnableLambda(format_retriever) | retriever | RunnableLambda(format_docs)
                } | RunnableLambda(format_prompt) | self.prompt_template | RunnableLambda(print_prompt)
                 | self.model | StrOutputParser())

        conversion_chain = RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="question",
            history_messages_key="history",
        )
        return conversion_chain



