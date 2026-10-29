from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

vector = embeddings.embed_query("What is machine learning?")

print("Embedding created successfully!")
print("Vector length:", len(vector))
print("First 5 values:", vector[:5])
