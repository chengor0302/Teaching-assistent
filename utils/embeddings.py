import os
from dotenv import load_dotenv
from langchain_aws import BedrockEmbeddings

load_dotenv()

def get_cohere_embeddings():
    """
    Initialize Cohere embeddings via AWS Bedrock.
    """
    return BedrockEmbeddings(
        model_id="cohere.embed-multilingual-v3",
        region_name=os.getenv("AWS_REGION", "us-east-1")
    )
