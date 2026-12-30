# Amazon Bedrock Knowledge Bases and RAG

Retrieval-Augmented Generation (RAG) connects a foundation model to your own data. When a user asks a question, the system first retrieves the most relevant chunks from a knowledge base, then gives those chunks to the model as context, so the answer is grounded in your documents instead of only the model's training data.

Amazon Bedrock Knowledge Bases is a managed AWS service for RAG. You point it at a data source such as an Amazon S3 bucket containing PDFs, text, or markdown files. Bedrock splits the documents into chunks, creates embeddings with an embedding model such as Amazon Titan Text Embeddings, and stores the vectors in a vector store such as Amazon OpenSearch Serverless.

After the knowledge base is created, you must sync the data source so Bedrock ingests the documents. When documents change, sync again so answers use the latest content.

To ask questions, an application calls the Bedrock Agent Runtime RetrieveAndGenerate API with the knowledge base ID and a foundation model. The response contains a generated answer plus citations showing which source chunks were used. Citations are important because they let users verify the answer.

Model access must be enabled in the AWS account and region before a foundation model can be used. Some AWS resources used by a knowledge base can create cost, so students should check pricing, set a billing alert, and delete test resources after learning.
