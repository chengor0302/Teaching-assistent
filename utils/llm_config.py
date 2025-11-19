import os
from dotenv import load_dotenv
from langchain_aws import ChatBedrock

load_dotenv()

def get_sonnet_llm():
    """
    Initialize Claude 3.5 Sonnet via AWS Bedrock for class description generation.
    """
    return ChatBedrock(
        model_id="anthropic.claude-3-5-sonnet-20241022-v2:0",
        model_kwargs={"temperature": 0.7, "max_tokens": 2000},
        region_name=os.getenv("AWS_REGION", "us-east-1")
    )

def get_haiku_llm():
    """
    Initialize Claude 3 Haiku via AWS Bedrock for proof examination.
    """
    return ChatBedrock(
        model_id="anthropic.claude-3-haiku-20240307-v1:0",
        model_kwargs={"temperature": 0.3, "max_tokens": 1500},
        region_name=os.getenv("AWS_REGION", "us-east-1")
    )
