from ..retrievers.graph_retriever import GraphRAGRetriever

graph_retriever = GraphRAGRetriever().retrieve

# (text_retriever and llm placeholders for now)
def text_retriever(query, request_id=""):
    return ["[FAISS placeholder: clinical notes]"]

def llm(query, context):
    return f"[LLM placeholder answer for: '{query}'] with context:\n{context}"
