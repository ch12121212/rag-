#  创建一个向量数据库
from langchain_chroma import Chroma
import config_data as config


class VectorStoresService(object):
    def __init__(self, embedding):
        self.embedding = embedding  # 嵌入模型
        self.Vector_store = Chroma(
            collection_name=config.collection_name,  # 数据库表名
            persist_directory=config.persist_directory,  # 持久化数据库路径
            embedding_function=self.embedding,
        )

    def get_retriever(self):
        return self.Vector_store.as_retriever(search_kwargs={"k": config.similarity_top_k})


if __name__ == "__main__":
    from langchain_community.embeddings import DashScopeEmbeddings
    service = VectorStoresService(DashScopeEmbeddings(model="text-embedding-v4")).get_retriever()
    res = service.invoke("我体重180斤，尺码推荐")
    for i in res:
        print(i.page_content)




