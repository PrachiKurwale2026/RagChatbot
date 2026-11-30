# RagChatbot

# 🤖 RAG-Based AI/ML Interview Preparation Chatbot

An AI-powered chatbot that helps users prepare for AI/ML interviews by providing answers using Retrieval-Augmented Generation (RAG).

## ✨ Features

- Answers AI/ML interview questions.
- Retrieves relevant information from a custom knowledge base.
- Uses semantic search to find relevant content.
- Generates context-based answers using an LLM.
- Provides an interactive chatbot interface.

## 🛠️ Tech Stack

- Python
- Flask
- LangChain
- ChromaDB
- Hugging Face (`all-MiniLM-L6-v2`)
- Groq API
- HTML, CSS, JavaScript

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/PrachiKurwale2026/RagChatbot.git
cd RagChatbot
```

**2. Create a virtual environment**

```bash
python3 -m venv venv
```

**3. Activate the environment**

For macOS/Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Add your Groq API key**

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key
```

**6. Run the application**

```bash
python app.py
```

Open the local URL shown in your terminal.

## 🔄 How It Works

User Question → Text Embedding → ChromaDB Search → Relevant Context → Groq LLM → Answer

