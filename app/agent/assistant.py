# app/agent/assistant.py

import uuid
from app.agent.tools import graph_retriever, text_retriever, llm
from app.services.logging_service import log_service
from app.services.graph_to_text import graph_to_text


async def run_agent(query: str):
    """
    Main orchestration function:
    1. Retrieve ontology triples via SPARQL (mocked).
    2. Convert triples -> natural text via GraphToText.
    3. Retrieve supporting EHR passages via FAISS retriever.
    4. Send everything to LLM for reasoning + answer generation.
    """

    request_id = str(uuid.uuid4())
    log_service.log(request_id, "QueryReceived", query, "")

    # 1️⃣ GraphRAG – ontology facts
    triples = graph_retriever(query, request_id)

    # ✅ Convert triples into natural sentences
    ontology_facts = graph_to_text.convert(triples, request_id)

    # 2️⃣ EHR / FAISS text retrieval
    ehr_passages = text_retriever(query, request_id)

    # 3️⃣ Prepare context for LLM
    context = "\n".join(ontology_facts + ehr_passages)

    # 4️⃣ Ask the LLM
    answer = llm.generate(query, context, request_id)

    # ✅ Final structured response
    return {
        "answer": answer,
        "ontology_facts": ontology_facts,
        "ehr_passages": ehr_passages,
        "tool_log": {"request_id": request_id},
    }
