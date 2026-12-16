
import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma


BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

VECTOR_DB_PATH = str(BASE_DIR / "vector_db")

MODEL_NAME = "models/gemini-embedding-001"


@lru_cache(maxsize=1)
def get_embeddings():
    return GoogleGenerativeAIEmbeddings(
        model=MODEL_NAME,
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )


def get_vector_store():
    return Chroma(
        collection_name="nexamind_gemini_documents",
        embedding_function=get_embeddings(),
        persist_directory=VECTOR_DB_PATH
    )


def store_documents(chunks):
    vector_store = get_vector_store()

    if not chunks:
        raise ValueError("No document chunks found")

    vector_store.add_documents(chunks)

    return vector_store


def search_documents(query, k=3):
    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query,
        k=k
    )

    return results
