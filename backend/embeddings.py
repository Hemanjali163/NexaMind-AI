from functools import lru_cache
from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


BASE_DIR = Path(__file__).resolve().parent.parent

VECTOR_DB_PATH = str(BASE_DIR / "vector_db")

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )


def get_vector_store():
    return Chroma(
        collection_name="nexamind_documents",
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
