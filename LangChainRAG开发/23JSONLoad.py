from langchain_community.document_loaders.json_loader import JSONLoader

load = JSONLoader(file_path="./data/stu.json",
                  jq_schema=".[]",  # jq查询
                  text_content=False,   # 判断是否为字符串默认为True
                  json_lines=True   # 判断是否为json_lines格式默认为False
                  )

loader = load.load()
print(loader)
loader2 = load.lazy_load()
for i in loader2:
    print(i)