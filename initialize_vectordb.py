#!/usr/bin/env python3
"""
Initialize ChromaDB Vector Store

This script loads all PDF documents from the documents/ folder,
chunks them, and creates a ChromaDB vector store for the RAG system.
"""

import os
from dotenv import load_dotenv
from utils.vector_store import (
    load_documents_from_folder,
    chunk_data,
    create_embeddings_chroma
)

# Load environment variables
load_dotenv()

def main():
    print("=" * 60)
    print("ChromaDB Vector Store Initialization")
    print("=" * 60)

    # Check if documents folder exists
    documents_folder = './documents'
    if not os.path.exists(documents_folder):
        print(f"\nError: Documents folder '{documents_folder}' not found!")
        print("Please create the folder and add PDF files to it.")
        return

    # Load documents
    print(f"\nLoading documents from '{documents_folder}'...")
    documents = load_documents_from_folder(documents_folder)

    if not documents:
        print("\nNo PDF documents found in documents folder!")
        print("Please add PDF files to the 'documents/' folder and try again.")
        return

    print(f"Loaded {len(documents)} document pages")

    # Chunk documents
    print("\nSplitting documents into chunks...")
    chunks = chunk_data(documents, chunk_size=512, chunk_overlap=50)
    print(f"Created {len(chunks)} chunks")

    # Create vector store
    print("\nCreating ChromaDB vector store...")
    print("(This may take a few minutes depending on the number of documents)")

    try:
        vector_store = create_embeddings_chroma(chunks, persist_directory='./chromadb')
        print("\n✓ Vector store created successfully!")
        print(f"✓ Stored {len(chunks)} chunks in ChromaDB")
        print(f"✓ Vector store location: ./chromadb")

        # Test the vector store
        print("\nTesting vector store with sample query...")
        test_query = "mathematics"
        results = vector_store.similarity_search(test_query, k=2)
        print(f"✓ Found {len(results)} relevant chunks for query '{test_query}'")

        print("\n" + "=" * 60)
        print("Initialization completed!")
        print("You can now use the class description generator in the application.")
        print("=" * 60)

    except Exception as e:
        print(f"\n✗ Error creating vector store: {str(e)}")
        print("\nPlease check:")
        print("1. Your AWS credentials are configured correctly in .env")
        print("2. You have access to AWS Bedrock")
        print("3. The Cohere embedding model is available in your region")

if __name__ == "__main__":
    main()
