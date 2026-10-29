from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

# Read our knowledge file
with open("data/knowledge.txt", "r") as file:
    text = file.read()

# Convert text into a LangChain Document
document = Document(page_content=text)

# Create ChromaDB database
db = Chroma.from_documents(
    documents=[document],
    embedding=embeddings,
    persist_directory="./chroma_db"
)

print("ChromaDB created successfully!")
