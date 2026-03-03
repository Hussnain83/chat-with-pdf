from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

def get_vectorstore(text_chunks, api_key):
    docs = [Document(page_content=t) for t in text_chunks]

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=api_key
    )

    vectorstore = FAISS.from_documents(docs, embeddings)
    return vectorstore
