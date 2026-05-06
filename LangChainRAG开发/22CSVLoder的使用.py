from langchain_community.document_loaders.csv_loader import CSVLoader

csv_loder = CSVLoader(file_path="./data/stu.csv",
                      csv_args={
                          "delimiter": ",",  # 分隔符为英文逗号
                          "quote char": '"',  # 引号格式为双引号
                                 },
                      encoding="utf-8"  # 编码格式转化为utf-8
                      )

#  加载数据全加载 load ->[Document，Document......]
data1 = csv_loder.load()
print(data1)

# 懒加载 lazy_load -> 迭代器[Document]
data2 = csv_loder.lazy_load()
for i in data2:
    print(i)