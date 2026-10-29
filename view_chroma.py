from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


# Load the same embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)


# Load our ChromaDB
db = Chroma(
    persist_directory="./chroma_db_v2",
    embedding_function=embeddings
)


# Get stored data
data = db.get(
    include=["documents", "embeddings"]
)


print("Number of documents:", len(data["documents"]))

print("\nFirst document:")
print(data["documents"][0])

print("\nVector:")
print(data["embeddings"][0])

print("\nVector dimension:")
print(len(data["embeddings"][0]))