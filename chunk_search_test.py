from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="./chroma_db_chunked",
    embedding_function=embeddings
)

question = "What is supervised learning?"

results = db.similarity_search(question, k=2)

print("\nRetrieved chunks:\n")

for i, result in enumerate(results, 1):
    print(f"--- Chunk {i} ---")
    print(result.page_content)
