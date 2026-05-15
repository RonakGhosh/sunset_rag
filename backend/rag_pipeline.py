
import os

from langchain_classic import python
from backend.reranker import rerank_chunks
from utils.pdf_loader import extract_text_from_pdf
from backend.chunking import chunk_document
from utils.embeddings import create_vectorstore
from backend.bm25_retriever import build_bm25
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from utils.embeddings import get_embedding_model

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


def ingest_pdf(pdf_path):
    """
    Complete PDF ingestion pipeline
    """

    print("Extracting text from PDF...")
    text = extract_text_from_pdf(pdf_path)

    print("Chunking document...")
    chunks = chunk_document(text)
    build_bm25(chunks)
    print(f"Generated {len(chunks)} chunks")

    print("Creating vectorstore...")
    vectorstore = create_vectorstore(chunks)

    
    os.makedirs("vectorstore", exist_ok=True)

    vectorstore.save_local("vectorstore/faiss_index")

    print("Vectorstore saved successfully")

    return vectorstore, chunks



from langchain_community.vectorstores import FAISS
from utils.embeddings import get_embedding_model



import os

from langchain_community.vectorstores import FAISS
from utils.embeddings import get_embedding_model


def load_vectorstore():
    """
    Load saved FAISS vectorstore
    """

    index_path = "vectorstore/faiss_index"

    if not os.path.exists(index_path):
        raise FileNotFoundError(
            "FAISS index not found. Run test_ingestion.py first."
        )

    vectorstore = FAISS.load_local(
        index_path,
        get_embedding_model(),
        allow_dangerous_deserialization=True
    )

    return vectorstore


from backend.bm25_retriever import bm25_search

def retrieve_relevant_chunks(query, k=5):

    vectorstore = load_vectorstore()

    dense_docs = vectorstore.similarity_search(
        query,
        k=k
    )

    bm25_docs = bm25_search(
        query,
        top_k=k
    )

    merged_chunks = []

    seen = set()

    # Dense retrieval
    for doc in dense_docs:

        text = doc.page_content.strip()
        metadata = doc.metadata
        if text not in seen:

            seen.add(text)

            merged_chunks.append({
                "text": text,
                "source": metadata.get("source", "Unknown"),
                "page": metadata.get("page", 0)
            })

    # BM25 retrieval
    for doc in bm25_docs:

        text = doc["text"].strip()

        if text not in seen:

            seen.add(text)

            merged_chunks.append(text)

    final_chunks = []

    for idx, chunk in enumerate(merged_chunks[:k]):

        final_chunks.append({
            "citation_id": idx + 1,
            "text": chunk["text"],
            "source": chunk["source"],
            "page": chunk["page"]
        })

    reranked_chunks = rerank_chunks(
    query=query,
    chunks=final_chunks,
    top_k=k
    )

    return reranked_chunks


def ingest_multiple_pdfs(pdf_paths):

    all_documents = []

    for pdf in pdf_paths:

        pdf_path = pdf["path"]

        pdf_name = pdf["name"]

        loader = PyPDFLoader(pdf_path)

        pages = loader.load()

        for page in pages:

            page.metadata["source"] = pdf_name

        all_documents.extend(pages)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    split_docs = splitter.split_documents(
        all_documents
    )

    texts = []

    metadatas = []

    for doc in split_docs:

        texts.append(doc.page_content)

        metadatas.append({
            "source": doc.metadata.get(
                "source",
                "Unknown PDF"
            ),
            "page": doc.metadata.get(
                "page",
                0
            )
        })

    vectorstore = FAISS.from_texts(
        texts=texts,
        embedding=get_embedding_model(),
        metadatas=metadatas
    )

    vectorstore.save_local(
        "vectorstore/faiss_index"
    )

    build_bm25(texts)

