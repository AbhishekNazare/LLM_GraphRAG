# app/agent/tools.py

from ..retrievers.graph_retriever import GraphRAGRetriever
from ..retrievers.text_retriever import FAISSRetriever
from ..services.llm_service import llm_service, embedding_service

# Initialize retrievers
graph_retriever = GraphRAGRetriever().retrieve
text_retriever = FAISSRetriever().retrieve

# Use the shared services
llm = llm_service
embeddings = embedding_service
