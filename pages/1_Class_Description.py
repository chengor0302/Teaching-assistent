import streamlit as st
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from utils.llm_config import get_sonnet_llm
from utils.vector_store import load_embeddings_chroma

st.set_page_config(
    page_title="Class Description Generator",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Class Description Generator")

st.markdown("""
Generate comprehensive class descriptions based on your educational materials.
The system retrieves relevant information from your document collection and uses Claude 3.5 Sonnet to create detailed descriptions.
""")

# Check if ChromaDB exists
chromadb_path = './chromadb'
chromadb_exists = os.path.exists(chromadb_path) and os.path.isdir(chromadb_path)

if not chromadb_exists:
    st.warning("""
    **ChromaDB not found!**

    Please add your educational documents to the `documents/` folder and run the setup to create the vector database.
    You can do this by adding PDF files to the documents folder and running the initialization script.
    """)
else:
    st.success("Vector database loaded successfully!")

# Button to reveal input
if 'show_input' not in st.session_state:
    st.session_state.show_input = False

if st.button("Create Class Description", type="primary"):
    st.session_state.show_input = True

if st.session_state.show_input:
    st.divider()

    # Subject input
    subject = st.text_input(
        "Enter the subject or topic:",
        placeholder="e.g., Linear Algebra, Calculus, Machine Learning, etc.",
        help="Enter the subject for which you want to generate a class description"
    )

    # Additional context (optional)
    additional_context = st.text_area(
        "Additional context (optional):",
        placeholder="Any specific aspects you want to focus on...",
        help="Provide any additional context or specific requirements for the class description"
    )

    # Generate button
    if st.button("Generate Description", type="secondary"):
        if not subject:
            st.error("Please enter a subject!")
        elif not chromadb_exists:
            st.error("ChromaDB not initialized. Please add documents and run the setup first.")
        else:
            try:
                with st.spinner("Generating class description..."):
                    # Load vector store
                    vector_store = load_embeddings_chroma(persist_directory=chromadb_path)

                    # Create retriever
                    retriever = vector_store.as_retriever(
                        search_type='similarity',
                        search_kwargs={'k': 5}
                    )

                    # Create prompt template
                    prompt = PromptTemplate.from_template("""You are an expert educator tasked with creating a comprehensive class description.

Based on the following context from educational materials, create a detailed class description for: {subject}

Context:
{context}

Additional requirements:
{additional_context}

Please provide a well-structured class description that includes:
1. Course overview and objectives
2. Key topics and concepts covered
3. Learning outcomes
4. Prerequisites (if applicable)
5. Teaching methodology

Class Description:""")

                    # Get LLM
                    llm = get_sonnet_llm()

                    # Format documents function
                    def format_docs(docs):
                        return "\n\n".join([doc.page_content for doc in docs])

                    # Create chain
                    chain = (
                        {
                            "context": retriever | format_docs,
                            "subject": RunnablePassthrough(),
                            "additional_context": lambda x: additional_context if additional_context else "None"
                        }
                        | prompt
                        | llm
                        | StrOutputParser()
                    )

                    # Generate description
                    result = chain.invoke(subject)

                    # Display result
                    st.divider()
                    st.subheader("Generated Class Description")
                    st.markdown(result)

                    # Download button
                    st.download_button(
                        label="Download Description",
                        data=result,
                        file_name=f"{subject.replace(' ', '_')}_description.txt",
                        mime="text/plain"
                    )

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                st.info("Make sure your AWS credentials are configured correctly and you have access to Bedrock.")

st.divider()

# Instructions section
with st.expander("How to use this tool"):
    st.markdown("""
    1. Click the **"Create Class Description"** button
    2. Enter the subject or topic you want a class description for
    3. Optionally add any additional context or specific requirements
    4. Click **"Generate Description"** to create the class description
    5. The system will retrieve relevant information from your documents and generate a comprehensive description
    6. You can download the generated description using the download button

    **Note:** Make sure you have:
    - Added PDF documents to the `documents/` folder
    - Initialized the ChromaDB vector database
    - Configured your AWS credentials in the `.env` file
    """)
