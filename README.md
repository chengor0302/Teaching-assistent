# Teaching Assistant App

An AI-powered teaching assistant application built with Streamlit, LangChain, and AWS Bedrock. This app provides two main features:

1. **Class Description Generator** - Generate comprehensive class descriptions using RAG (Retrieval Augmented Generation) over educational materials
2. **Proof Examiner** - Evaluate mathematical proofs with AI-powered feedback

## Features

### 🎓 Class Description Generator
- Uses RAG to retrieve relevant information from your educational documents
- Generates detailed class descriptions using Claude 3.5 Sonnet
- Supports custom context and requirements
- Download generated descriptions

### ✅ Proof Examiner
- Compare student proofs against reference proofs
- AI-powered evaluation using Claude 3 Haiku
- Detailed feedback on correctness, completeness, and clarity
- Customizable evaluation criteria
- Download evaluation reports

## Tech Stack

- **Frontend**: Streamlit
- **LLM Framework**: LangChain
- **LLM Models**: AWS Bedrock (Claude 3.5 Sonnet, Claude 3 Haiku)
- **Embeddings**: Cohere via AWS Bedrock
- **Vector Store**: ChromaDB
- **Document Processing**: PyPDF

## Prerequisites

- Python 3.13+
- AWS Account with Bedrock access
- AWS credentials configured with Bedrock permissions
- Access to Claude models and Cohere embeddings in Bedrock

## Installation

1. **Clone the repository**
   ```bash
   cd Teaching-assistent
   ```

2. **Install dependencies using uv**
   ```bash
   uv sync
   ```

3. **Configure environment variables**

   Edit the `.env` file and add your AWS profile:
   ```env
   AWS_PROFILE=your_aws_profile_name
   AWS_REGION=us-east-1
   ```

## Setup

### Initialize the Vector Database

1. **Add educational documents**
   - Place your PDF files in the `documents/` folder
   - Examples: textbooks, lecture notes, course materials

2. **Run the initialization script**
   ```bash
   uv run python initialize_vectordb.py
   ```

   This will:
   - Load all PDF documents from the `documents/` folder
   - Chunk the documents for optimal retrieval
   - Create embeddings using Cohere (via Bedrock)
   - Store everything in ChromaDB at `./chromadb`

## Running the App

Start the Streamlit app:

```bash
uv run streamlit run main.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

### Class Description Generator

1. Navigate to the "Class Description" page from the sidebar
2. Click "Create Class Description"
3. Enter the subject or topic
4. Optionally add additional context
5. Click "Generate Description"
6. Download the generated description if needed

### Proof Examiner

1. Navigate to the "Proof Examiner" page from the sidebar
2. Click "Examine Proof"
3. Enter the reference proof (correct version) in the left text area
4. Enter the student's proof in the right text area
5. Select evaluation focus areas (optional)
6. Click "Submit for Evaluation"
7. Review the detailed feedback
8. Download the evaluation report if needed

## Project Structure

```
Teaching-assistent/
├── main.py                      # Home page and app entry point
├── pages/
│   ├── 1_Class_Description.py   # Class description generator page
│   └── 2_Proof_Examiner.py      # Proof examiner page
├── utils/
│   ├── llm_config.py            # Bedrock LLM configuration
│   ├── embeddings.py            # Cohere embeddings setup
│   └── vector_store.py          # ChromaDB management
├── documents/                   # Place your PDF documents here
├── chromadb/                    # Vector store (auto-generated)
├── initialize_vectordb.py       # Setup script for vector database
├── .env                         # Environment configuration
├── pyproject.toml              # Project dependencies
└── README.md                   # This file
```

## AWS Bedrock Configuration

### Required Models

Ensure you have access to these models in your AWS Bedrock account:

- `anthropic.claude-3-5-sonnet-20241022-v2:0` (for class descriptions)
- `anthropic.claude-3-haiku-20240307-v1:0` (for proof examination)
- `cohere.embed-english-v3` (for embeddings)

### Setting Up AWS Credentials

Option 1: AWS Profile (recommended)
```bash
aws configure --profile your_profile_name
```

Option 2: Environment variables
```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_REGION=us-east-1
```

## Troubleshooting

### ChromaDB Not Found
- Make sure you've run `initialize_vectordb.py`
- Check that PDF files exist in the `documents/` folder

### AWS Credentials Error
- Verify your AWS profile name in `.env`
- Ensure your AWS credentials have Bedrock access
- Check that you have access to the required models in your region

### Embedding/LLM Errors
- Confirm Bedrock service is available in your region
- Verify model access in AWS Bedrock console
- Check your IAM permissions for Bedrock

## Development

To add new features or modify existing ones:

1. **Add new pages**: Create files in `pages/` with format `N_Page_Name.py`
2. **Modify LLM settings**: Edit `utils/llm_config.py`
3. **Change embeddings**: Edit `utils/embeddings.py`
4. **Customize chunking**: Modify `utils/vector_store.py`

## License

This project is for educational purposes.

## Support

For issues or questions, please check:
- AWS Bedrock documentation
- LangChain documentation
- Streamlit documentation