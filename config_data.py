md5_path = "./md5.txt"

# chroma
collection_name = "test"
persist_directory = "./chroma_db"

# text_splitter
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n",  "。", ""]
max_split_length = 1000

# vector_store
similarity_top_k = 1
embedding_model = "text-embedding-v4"
model = "qwen3-max"

session_config = {
    "configurable": {
        "session_id": "session_id_1",
    }
}