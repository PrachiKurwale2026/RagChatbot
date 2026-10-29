from flask import Flask, render_template, request, jsonify
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from groq import Groq
import os


app = Flask(__name__)


embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)


# 2. Load ChromaDB
db = Chroma(
    persist_directory="./chroma_db_v2",
    embedding_function=embeddings
)


# 3. Create Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# 4. Homepage
@app.route("/")
def home():
    return render_template("index.html")


# 5. Ask endpoint
@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json()

    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "answer": "Please enter a question."
        })


    # Retrieve relevant chunks
    results = db.similarity_search(
        question,
        k=4
    )


    # Combine retrieved chunks
    context = "\n\n".join(
        result.page_content
        for result in results
    )


    # Create prompt
    prompt = f"""
You are an AI/ML interview preparation assistant.

Answer the user's question using only the information provided in the context.

Rules:
- Give a clear and beginner-friendly answer.
- Keep the answer concise but complete.
- Use bullet points when helpful.
- If the context does not contain the answer, say:
  "I don't have enough information in my knowledge base to answer this."
- Do not make up information.

Context:
{context}

Question:
{question}

Answer:
"""


    # Send to Groq
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )


    answer = response.choices[0].message.content


    return jsonify({
        "answer": answer
    })


if __name__ == "__main__":
    app.run(debug=True)