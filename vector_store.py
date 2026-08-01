"""
vector_store.py

Responsible for:
1. Splitting transcript into chunks
2. Generating local embeddings
3. Storing embeddings in FAISS
"""

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    EMBEDDING_MODEL
)


def create_vector_store(transcript: str):

    # ------------------------------------------
    # Step 1: Split transcript into chunks
    # ------------------------------------------

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = splitter.create_documents([transcript])

    print(f"Total Chunks Created: {len(chunks)}")

    # ------------------------------------------
    # Step 2: Generate embeddings locally
    # ------------------------------------------

    print("Generating local embeddings...")

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    # ------------------------------------------
    # Step 3: Store vectors in FAISS
    # ------------------------------------------

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    print("Vector Store Created Successfully.")

    return vector_store