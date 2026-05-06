from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = TextLoader("./data/python基础语法", encoding="utf-8")

res = loader.load()  # 加载数据只有一个Document

splitter = RecursiveCharacterTextSplitter(   # 创建一个文本分割器
    chunk_size=1000,  # 块大小
    chunk_overlap=200,  # 块重叠大小
    length_function=len,  # 块大小计算函数
    separators=["\n\n", "\n", "(?<=\. )", " ", ""],  # 块分隔符
)

splitter_loader = splitter.split_documents(res)  # 分割数据
print(splitter_loader)
for doc in splitter_loader:
    print("="*20,doc,"="*20)