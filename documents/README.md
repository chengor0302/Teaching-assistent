# Documents Folder

This folder is where you should place your educational PDF documents for the RAG (Retrieval Augmented Generation) system.

## Setup Instructions

1. **Add Your Documents**
   - Place your PDF files in this folder
   - Supported formats: PDF only
   - Examples: textbooks, lecture notes, course materials, educational papers

2. **Initialize ChromaDB**
   - Run the `initialize_vectordb.py` script from the project root:
     ```bash
     uv run python initialize_vectordb.py
     ```
   - This will process all PDF files and create the ChromaDB vector store

3. **Start Using the App**
   - Once the vector store is created, you can use the Class Description Generator
   - The system will retrieve relevant information from your documents

## Recommended Document Types

- Textbooks (mathematics, science, etc.)
- Lecture notes and slides
- Course syllabi
- Educational research papers
- Study guides and reference materials

## Tips

- Use descriptive filenames for your documents
- Organize related materials together
- Larger documents will be automatically chunked for better retrieval
- You can add more documents anytime and re-run the initialization script
