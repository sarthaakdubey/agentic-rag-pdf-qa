from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from groq import Groq




loader=PyPDFLoader(r"C:\Retarted\java dsa\college work\devOps\data\EJ1172284.pdf")
docs =loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = text_splitter.split_documents(docs)

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")



vectorstore = FAISS.from_documents(chunks, embeddings)

print("Vector database created")



query = input("Ask a question from the PDF: ")


# 6️⃣ Retrieve Relevant Chunks
docs = vectorstore.similarity_search(query, k=3)

context = "\n".join([doc.page_content for doc in docs])


# 7️⃣ Send to Groq LLM
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

prompt = f"""
Answer the question based on the context below.

Context:
{context}

Question:
{query}
"""

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

# 8️⃣ Print Answer
print("\nAnswer:\n")
print(response.choices[0].message.content)