# Agentic PDF Question Answering System (RAG)

This project implements an **Agentic AI-based Retrieval Augmented Generation (RAG) system** that allows users to ask questions from a PDF document.
The system retrieves relevant information from the document using **vector embeddings and similarity search**, then generates answers using an **LLM via the Groq API**.

---

## 🚀 Features

* 📄 Load and process PDF documents
* ✂️ Intelligent text chunking
* 🔎 Semantic search using embeddings
* 🧠 Vector database using FAISS
* 🤖 LLM-powered question answering
* ⚡ Fast inference using Groq (Llama 3)

---

## 🧠 How It Works

1. **PDF Loading**
   The system loads a PDF document using `PyPDFLoader`.

2. **Text Splitting**
   The document is split into smaller chunks using `RecursiveCharacterTextSplitter`.

3. **Embedding Generation**
   Each chunk is converted into vector embeddings using HuggingFace's
   `sentence-transformers/all-MiniLM-L6-v2`.

4. **Vector Storage**
   The embeddings are stored in a **FAISS vector database**.

5. **User Query**
   The user asks a question related to the document.

6. **Similarity Search**
   The system retrieves the most relevant document chunks.

7. **LLM Response Generation**
   The retrieved context is sent to **Llama 3 via Groq API**, which generates the final answer.

---

## 🛠️ Tech Stack

* **Python**
* **LangChain**
* **HuggingFace Embeddings**
* **FAISS Vector Database**
* **Groq API**
* **Llama 3 Model**

---

## 📂 Project Structure

```
agentic-pdf-rag/
│
├── app.py                # Main application script
├── requirements.txt      # Project dependencies
├── README.md             # Project documentation
├── .gitignore
│
└── data/
    └── EJ1172284.pdf     # Sample PDF used for testing
```

---

## ⚙️ Installation

Clone the repository

```
git clone https://github.com/yourusername/agentic-pdf-rag.git
cd agentic-pdf-rag
```

Create a virtual environment

```
python -m venv venv
```

Activate environment

**Windows**

```
venv\Scripts\activate
```

**Mac/Linux**

```
source venv/bin/activate
```

Install dependencies

```
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_groq_api_key_here
```

---

## ▶️ Running the Application

Run the script:

```
python app.py
```

Then ask a question related to the PDF.

Example:

```
Ask a question from the PDF:
What is the main objective of the research paper?
```

The system will retrieve relevant context and generate an answer.

---

## 💡 Example Workflow

```
User Question
     ↓
Vector Similarity Search (FAISS)
     ↓
Relevant Context Retrieved
     ↓
LLM (Llama 3 via Groq)
     ↓
Generated Answer
```

---

## 📈 Future Improvements

* Streamlit Web Interface
* Multi-PDF support
* Persistent vector database
* Conversation memory
* Deployment using Docker
* Integration with cloud vector databases

---

## 👨‍💻 Author

**Sarthak Dubey**

BTech CSE | AI & Full Stack Development
Interested in **AI systems, RAG pipelines, and scalable ML applications**

---

## ⭐ Acknowledgements

* LangChain
* HuggingFace
* FAISS
* Groq
