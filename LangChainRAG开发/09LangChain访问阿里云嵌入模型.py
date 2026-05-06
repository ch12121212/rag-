from langchain_community.embeddings import DashScopeEmbeddings

model = DashScopeEmbeddings(model="text-embedding-v1")

res = model.embed_query("你好")
print(res)

res2 = model.embed_documents(["你好", "世界"])
print(res2)

