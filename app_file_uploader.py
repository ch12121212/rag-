#  基于streamlit完成web网页上传服务
#  当web页面发生变化，则代码会重新执行
import time

import streamlit as st
from knowledage_base import KnowledgeBaseService

st.title("知识库更新操作")  # 生成标题标题

upload_file = st.file_uploader("请上传文件",  # 生成上传文件框
                               type=["txt", "pdf", "docx"],  # 指定上传的文件类型
                               accept_multiple_files=False  # 指定是否允许上传多个文件 FALSE表示只能上传一个文件
                               )

#  session_state是streamlit提供的session对象，用于存储会话数据 为字典存储会话数据
if "service" not in st.session_state:
    st.session_state.service = KnowledgeBaseService()

if upload_file is not None:
    # 获取上传文件的名称
    file_name = upload_file.name
    # 获取上传文件的内容
    file_content = upload_file.read()
    # 获取上传文件的大小
    file_size = upload_file.size / 1024  # 字节数 kb
    # 获取上传文件的类型
    file_type = upload_file.type

    st.subheader(f"文件名：{file_name}")  # 创建子标题
    st.write(f"文件类型：{file_type}", f"文件大小：{file_size:.2f} KB")  # 创建文本

    #  getvalue-> bytes ->decode(解码器转化为“utf-8”)
    text = upload_file.getvalue().decode("utf-8")  # 获取内容并返回字符串
    with st.spinner("正在处理..."):  # 创建加载框 会有一个转圈动画
        time.sleep(1)
        result = st.session_state.service.upload_by_str(text, file_name)
        st.write(result)

