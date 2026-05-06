#  知识库基本服务
#  md5为16进制字符串 且有32 位

import os
import config_data as config
import hashlib as hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime


def check_md5(md5_str: str):  # 检查md5是否被处理过 返回False 未处理过
    if not os.path.exists(config.md5_path):  # 判断md5文件是否存在
        open(config.md5_path, "w", encoding="utf-8").close()  # 创建md5文件 打开md5文件再关闭
        return False
    else:
        for line in open(config.md5_path, "r", encoding="utf-8").readlines():  # 遍历md5文件
            line = line.strip()  # 处理：去除换行符与空格
            if line == md5_str:
                return True  # 被处理过
        return False


def save_md5(md5_str: str):  # 保存md5
    open(config.md5_path, "a", encoding="utf-8").write(md5_str + "\n")  # 追加写入


def get_string_md5(input_str: str, encoding="utf-8"):  # 将传入的字符串转换为MD5
    # 将字符串转换成字节码
    bytes_str = input_str.encode(encoding=encoding)
    md5_obj = hashlib.md5()  # 创建md5对象
    md5_obj.update(bytes_str)  # 更新内容传入要处理的字符串
    md5_hex = md5_obj.hexdigest()  # 得到MD5的16进制字符串
    return md5_hex


class KnowledgeBaseService(object):
    def __init__(self):
        os.makedirs(config.persist_directory, exist_ok=True)  # 如果数据库不存在则创建

        self.Chroma = Chroma(
            collection_name=config.collection_name,  # 数据库表名
            persist_directory=config.persist_directory,  # 数据库本地存储路径
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
        )
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,  # 块大小
            chunk_overlap=config.chunk_overlap,  # 块重叠大小
            length_function=len,  # 块大小计算函数
            separators=config.separators,  # 块分隔符
        )

    def upload_by_str(self, data: str, filename):
        md5_str = get_string_md5(data)
        if check_md5(md5_str):
            return "内容已在向量库"

        if len(data) > config.max_split_length:
            knowledge_chunks: list[str] = self.splitter.split_text(data)  # 分块
        else:
            knowledge_chunks = [data]

        metadata = {
            "source": filename,  # 来源
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "admin",
        }
        self.Chroma.add_texts(
            knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks]  # 元数据
        )

        save_md5(md5_str)

        return "[成功]内容存入向量库"


if __name__ == "__main__":  # 测试
    service = KnowledgeBaseService()
    result = service.upload_by_str("周杰伦是一个歌手", "周杰伦.txt")
    print(result)
    # save_md5("7a8941058aaf4df5147042ce104568da")
    # print(check_md5("7a8941058aaf4df5147042ce104568da"))

    # print(check_md5("7a8941058aaf4df5147042ce104568da"))

    # r1 = get_string_ma5("周杰伦")
    # r2 = get_string_ma5("周杰伦")
    # r3 = get_string_ma5("周杰伦2")
    # print(r1)
    # print(r2)
    # print(r3)
