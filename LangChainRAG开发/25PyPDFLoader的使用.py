from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    file_path="./data/python基础语法.pdf",
    #  mode="page",  # 默认为page模式，每个页面形成一个Document
    mode="single",   # 不管多少页子返回一个Document
    password="123456"
)
for doc in loader.lazy_load():
    print(doc)
