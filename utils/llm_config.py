import os
from dotenv import load_dotenv
from langchain_aws import ChatBedrock

load_dotenv()

def get_sonnet_llm():
    """
    Initialize Claude Sonnet 4.5 via AWS Bedrock for class description generation.
    """
    return ChatBedrock(
        model_id="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
        model_kwargs={"temperature": 0.7, "max_tokens": 2000},
        region_name=os.getenv("AWS_REGION", "us-east-1")
    )

def get_haiku_llm():
    """
    Initialize Claude Haiku 4.5 via AWS Bedrock for proof examination.
    """
    return ChatBedrock(
        model_id="us.anthropic.claude-haiku-4-5-20251001-v1:0",
        model_kwargs={"temperature": 0.3, "max_tokens": 5000},
        region_name=os.getenv("AWS_REGION", "us-east-1")
    )
