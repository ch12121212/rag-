from langchain_chroma import Chroma
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_community.embeddings import DashScopeEmbeddings

loader = CSVLoader(file_path="./data/stu.csv",
                   csv_args={
                       "delimiter": ",",  # 分隔符为英文逗号
                   },
                   source_column="name",  # 指定数据源列
                   encoding="utf-8"  # 编码格式转化为utf-8
                   )

documents = loader.load()

Vector_store = Chroma(
    collection_name="text",    # 向量数据库名称
    embedding_function=DashScopeEmbeddings(),  # 嵌入模型
    persist_directory="./data/chroma_db"   # 持久化数据库路径
)


#  实现向量增删检索
Vector_store.add_documents(
    documents=documents,
    ids=["id"+str(i) for i in range(1,len(documents)+1)]  # 指定id生成id
)

Vector_store.delete(ids=["id1"])

#  返回类型：list[Document]
result = Vector_store.similarity_search(
    "小王来了",  # 查询向量
    k=2  # 返回最相似的2个向量
)

print(result)