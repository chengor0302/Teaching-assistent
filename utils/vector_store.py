import os
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_chroma import Chroma
from langchain_core.documents import Document
from utils.embeddings import get_cohere_embeddings

def load_document(file_path: str) -> List[Document]:
    """
    Load a PDF document and return its pages as documents.

    Args:
        file_path: Path to the PDF file

    Returns:
        List of Document objects
    """
    _, extension = os.path.splitext(file_path)

    if extension == '.pdf':
        loader = PyPDFLoader(file_path)
        return loader.load()
    else:
        raise ValueError(f"Unsupported file type: {extension}")

def chunk_data(documents: List[Document], chunk_size: int = 512, chunk_overlap: int = 50) -> List[Document]:
    """
    Split documents into smaller chunks for better retrieval.

    Args:
        documents: List of documents to chunk
        chunk_size: Size of each chunk
        chunk_overlap: Overlap between chunks

    Returns:
        List of chunked documents
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return text_splitter.split_documents(documents)

def create_embeddings_chroma(chunks: List[Document], persist_directory: str = './chromadb') -> Chroma:
    """
    Create a new ChromaDB vector store from document chunks.

    Args:
        chunks: List of document chunks to embed
        persist_directory: Directory to persist the vector store

    Returns:
        Chroma vector store instance
    """
    embeddings = get_cohere_embeddings()
    return Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory=persist_directory
    )

def load_embeddings_chroma(persist_directory: str = './chromadb') -> Chroma:
    """
    Load an existing ChromaDB vector store.

    Args:
        persist_directory: Directory where the vector store is persisted

    Returns:
        Chroma vector store instance
    """
    embeddings = get_cohere_embeddings()
    return Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings
    )

def load_documents_from_folder(folder_path: str) -> List[Document]:
    """
    Load all PDF documents from a folder.

    Args:
        folder_path: Path to the folder containing PDF files

    Returns:
        List of all loaded documents
    """
    all_documents = []

    if not os.path.exists(folder_path):
        return all_documents

    for filename in os.listdir(folder_path):
        if filename.endswith('.pdf'):
            file_path = os.path.join(folder_path, filename)
            try:
                documents = load_document(file_path)
                all_documents.extend(documents)
            except Exception as e:
                print(f"Error loading {filename}: {e}")

    return all_documents
