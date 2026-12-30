"""
AWS mode: RAG with Amazon Bedrock Knowledge Bases.

Use this AFTER you create a Knowledge Base in your own AWS account
(steps in README.md). It calls RetrieveAndGenerate: Bedrock retrieves
chunks from your Knowledge Base and a foundation model writes the answer
with citations.

Setup:
  pip install boto3
  export AWS_REGION=us-east-1
  export BEDROCK_KNOWLEDGE_BASE_ID=XXXXXXXXXX
  export BEDROCK_MODEL_ARN=arn:aws:bedrock:us-east-1::foundation-model/amazon.nova-lite-v1:0
  aws configure   # or use AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY

Run:
  python3 bedrock_rag.py "What is regression testing?"
"""

import os
import sys

import boto3


def ask_bedrock(question):
    region = os.environ.get("AWS_REGION", "us-east-1")
    kb_id = os.environ["BEDROCK_KNOWLEDGE_BASE_ID"]
    model_arn = os.environ["BEDROCK_MODEL_ARN"]

    client = boto3.client("bedrock-agent-runtime", region_name=region)
    response = client.retrieve_and_generate(
        input={"text": question},
        retrieveAndGenerateConfiguration={
            "type": "KNOWLEDGE_BASE",
            "knowledgeBaseConfiguration": {
                "knowledgeBaseId": kb_id,
                "modelArn": model_arn,
            },
        },
    )

    print(response["output"]["text"])
    print("\nSources:")
    for citation in response.get("citations", []):
        for ref in citation.get("retrievedReferences", []):
            location = ref.get("location", {})
            s3 = location.get("s3Location", {})
            print("-", s3.get("uri", location))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python3 bedrock_rag.py "your question"')
        raise SystemExit(1)
    ask_bedrock(" ".join(sys.argv[1:]))
