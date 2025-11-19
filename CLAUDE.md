# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Hebrew-language AI-powered teaching assistant built with Streamlit, LangChain, and AWS Bedrock. The application provides three main features:

1. **Class Description Generator** - Uses RAG (Retrieval Augmented Generation) to generate comprehensive class descriptions from educational materials
2. **Proof Examiner** - Evaluates mathematical proofs by comparing student submissions against reference proofs
3. **Exam Creator** - Generates customized exams with three questions per subject at progressive difficulty levels (easy, medium, hard)

## Language & RTL Support

**Critical**: All UI text, prompts, and user-facing content are in **Hebrew**. The application implements comprehensive RTL (Right-to-Left) support through [utils/rtl_config.py](utils/rtl_config.py):

- All new pages must call `inject_rtl_css()` after `st.set_page_config()`
- UI strings, prompts, and markdown content must be in Hebrew
- Code comments and technical documentation can be in English
- LLM prompts to Claude models are in Hebrew to ensure proper Hebrew responses

## Development Commands

### Setup and Installation
```bash
# Install dependencies
uv sync

# Initialize vector database (required before first run)
uv run python initialize_vectordb.py
```

### Running the Application
```bash
# Start Streamlit app
uv run streamlit run main.py
```

### Vector Database Setup
Before using the Class Description Generator and Exam Creator:
1. Place PDF documents in the `documents/` folder
2. Run `uv run python initialize_vectordb.py` to create embeddings
3. This creates a ChromaDB vector store at `./chromadb`

## Architecture

### Application Structure

**Streamlit Multi-Page App**: The app follows Streamlit's multi-page structure:
- [main.py](main.py) - Home page and entry point
- [pages/1_Class_Description.py](pages/1_Class_Description.py) - RAG-based class description generator
- [pages/2_Proof_Examiner.py](pages/2_Proof_Examiner.py) - AI-powered proof evaluation
- [pages/3_Exam_Creator.py](pages/3_Exam_Creator.py) - RAG-based exam generation with difficulty levels

Each page is numbered (`1_`, `2_`, `3_`) to control sidebar ordering.

### Core Components

**LLM Configuration** ([utils/llm_config.py](utils/llm_config.py)):
- Uses AWS Bedrock ChatBedrock interface
- `get_sonnet_llm()`: Claude Sonnet 4.5 (temp=0.7, max_tokens=2000) for creative class description generation
- `get_haiku_llm()`: Claude Haiku 4.5 (temp=0.3, max_tokens=1500) for structured proof evaluation
- Models are region-aware and read from `.env`

**Embeddings** ([utils/embeddings.py](utils/embeddings.py)):
- Uses Cohere multilingual embeddings via Bedrock (`cohere.embed-multilingual-v3`)
- Multilingual support is crucial for Hebrew document processing
- Region configured via `AWS_REGION` environment variable

**Vector Store** ([utils/vector_store.py](utils/vector_store.py)):
- ChromaDB for vector storage and similarity search
- Document chunking: 512 characters with 50-character overlap
- PDF loading via PyPDFLoader
- Functions: `load_document()`, `chunk_data()`, `create_embeddings_chroma()`, `load_embeddings_chroma()`

### RAG Pipeline (Class Description Generator)

The RAG flow in [pages/1_Class_Description.py](pages/1_Class_Description.py):
1. User provides a subject/topic
2. Retriever performs similarity search (k=5) against ChromaDB
3. Retrieved chunks are formatted and passed as context
4. LangChain chain combines: `{context, subject, additional_context} → prompt → LLM → parser`
5. Response streams back to UI using `st.write_stream()`

### Proof Evaluation Pipeline

The evaluation flow in [pages/2_Proof_Examiner.py](pages/2_Proof_Examiner.py):
1. User provides reference proof and student proof
2. Both proofs are passed to Claude Haiku via structured prompt
3. Evaluation covers: correctness, completeness, clarity, logical flow, mathematical notation, assumptions
4. LLM returns detailed feedback with specific suggestions
5. Response streams back with download option

### Exam Creation Pipeline

The exam generation flow in [pages/3_Exam_Creator.py](pages/3_Exam_Creator.py):
1. User provides multiple subjects (one per line) and optional exam parameters
2. For each subject, the system retrieves relevant documents from ChromaDB (k=5)
3. A structured prompt instructs Claude Sonnet to generate exactly 3 questions:
   - Question 1: Easy difficulty (קל) - tests basic understanding
   - Question 2: Medium difficulty (בינוני) - requires deeper comprehension and application
   - Question 3: Hard difficulty (קשה) - demands critical thinking and synthesis
4. Questions are generated sequentially for each subject with streaming output
5. Complete exam is formatted with header (exam type, duration, instructions) and can be downloaded
6. All questions are based on the retrieved context to ensure relevance to course materials

### AWS Bedrock Integration

**Model IDs** (as of latest version):
- `us.anthropic.claude-sonnet-4-5-20250929-v1:0` - Class descriptions and exam generation
- `us.anthropic.claude-haiku-4-5-20251001-v1:0` - Proof examination
- `cohere.embed-multilingual-v3` - Embeddings

**Environment Configuration**: Create `.env` file:
```env
AWS_PROFILE=your_aws_profile_name
AWS_REGION=us-east-1
```

**Required Permissions**: IAM user/role needs:
- `bedrock:InvokeModel` for Claude models
- `bedrock:InvokeModel` for Cohere embeddings
- Model access must be enabled in AWS Bedrock console for your region

## Key Implementation Details

### LangChain Patterns

**Chain Construction**: The app uses LCEL (LangChain Expression Language):
```python
chain = (
    {"context": retriever | format_docs, "subject": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)
```

**Streaming**: Both features use `.stream()` for real-time response display via `st.write_stream()`

### Streamlit Session State

Pages use session state to control UI flow:
- `show_input` / `show_proof_input`: Toggle visibility of input forms
- Button clicks trigger state changes and use `st.rerun()` for reactive updates

### Document Processing

**Initialization Script** ([initialize_vectordb.py](initialize_vectordb.py)):
- Validates `documents/` folder exists
- Loads all PDFs from folder
- Chunks documents with configurable size/overlap
- Creates embeddings and stores in ChromaDB
- Includes test query to verify setup

## Common Development Patterns

### Adding a New Page

1. Create `pages/N_Page_Name.py` (N determines order)
2. Import and call RTL config:
   ```python
   from utils.rtl_config import inject_rtl_css
   st.set_page_config(page_title="כותרת בעברית", page_icon="🔷", layout="wide")
   inject_rtl_css()
   ```
3. All UI text must be in Hebrew
4. Follow existing patterns for session state and button interactions

### Modifying LLM Behavior

- Temperature and max_tokens in [utils/llm_config.py](utils/llm_config.py)
- Higher temperature (0.7) for creative tasks, lower (0.3) for structured tasks
- Prompts are in Hebrew - modify prompt templates in respective page files

### Changing Chunking Strategy

Edit [utils/vector_store.py](utils/vector_store.py) `chunk_data()`:
- `chunk_size`: Affects retrieval granularity (current: 512)
- `chunk_overlap`: Ensures context continuity (current: 50)
- Requires re-running `initialize_vectordb.py` to take effect

### Updating Embeddings Model

Edit [utils/embeddings.py](utils/embeddings.py) `get_cohere_embeddings()`:
- Change `model_id` to different Bedrock embedding model
- Verify multilingual support if keeping Hebrew content
- Requires ChromaDB re-initialization

## Troubleshooting

**ChromaDB Not Found**:
- Ensure `documents/` folder contains PDFs
- Run `uv run python initialize_vectordb.py`

**AWS Credentials Error**:
- Verify `.env` file contains correct `AWS_PROFILE` and `AWS_REGION`
- Test credentials: `aws bedrock list-foundation-models --region us-east-1`

**Model Access Denied**:
- Check AWS Bedrock console for model access in your region
- Some models require explicit access request
- Verify IAM permissions include `bedrock:InvokeModel`

**Hebrew Text Display Issues**:
- Confirm `inject_rtl_css()` is called on all pages
- Check browser developer console for CSS conflicts
- Test with different browsers if rendering issues persist

## Technical Stack

- **Python**: 3.13+
- **Package Manager**: uv
- **Frontend**: Streamlit 1.51+
- **LLM Framework**: LangChain 1.0+
- **Vector Store**: ChromaDB 1.0+
- **Cloud LLM**: AWS Bedrock (Claude Sonnet 4.5, Claude Haiku 4.5)
- **Embeddings**: Cohere Multilingual via Bedrock
- **Document Processing**: PyPDF 5.1+
- The UI is in hebrew
- The pdfs and RAG are originally in Hebrew