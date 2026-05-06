import time
from rag import RagService
import streamlit as st
import config_data as config

st.title("智能对话")
st.divider()  # 分割线

if "message" not in st.session_state:
    st.session_state["message"] = [{"role": "assistant", "content": "你好,有什么可以帮助您的"}]

if "rag" not in st.session_state:
    st.session_state["rag"] = RagService()

for message in st.session_state["message"]:
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    else:
        st.chat_message("assistant").write(message["content"])

prompt = st.chat_input()  # 用户输入

# ... existing code ...

if prompt:
    st.chat_message("user").write(prompt)  # 用户输入
    st.session_state["message"].append({"role": "user", "content": prompt})

    with st.spinner("正在处理..."):  # 创建加载框 会有一个转圈动画

        res_list = []


        def generate():
            for chunk in st.session_state["rag"].chain.stream({"question": prompt}, config.session_config):
                res_list.append(chunk)
                yield chunk


        st.chat_message("assistant").write_stream(generate)
        st.session_state["message"].append({"role": "assistant", "content": "".join(res_list)})

