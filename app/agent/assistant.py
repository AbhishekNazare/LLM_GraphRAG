import uuid
from ..agent.tools import graph_retriever, text_retriever, llm
from ..services.logging_service import log_service

async def run_agent(query: str):
    request_id = str(uuid.uuid4())
    log_service.log(request_id, "QueryReceived", query, "")

    # Run retrievers
    facts = graph_retriever(query, request_id)
    texts = text_retriever(query, request_id)

    context = "\n".join(facts + texts)
    answer = llm(query, context)
    log_service.log(request_id, "LLM", {"query": query, "context": context}, answer)

    return {
        "answer": answer,
        "ontology_facts": facts,
        "ehr_passages": texts,
        "tool_log": {"request_id": request_id}
    }
