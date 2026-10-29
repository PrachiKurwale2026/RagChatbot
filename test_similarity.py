from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)


db = Chroma(
    persist_directory="./chroma_db_v2",
    embedding_function=embeddings
)


question = "What is overfitting?"


results = db.similarity_search_with_score(
    question,
    k=3
)


for i, (document, score) in enumerate(results, start=1):

    print(f"\n--- Result {i} ---")

    print("Score:", score)

    print("Document:")
    print(document.page_content)