# app/retrievers/text_retriever.py

import faiss
import numpy as np
from app.services.llm_service import embedding_service
from app.services.logging_service import log_service
import uuid


class FAISSRetriever:
    def __init__(self, dim=None):
        # Auto-detect embedding size if not provided
        if dim is None:
            test_vec = embedding_service.encode(["test"], convert_to_tensor=True)
            dim = test_vec.shape[1]

        self.index = faiss.IndexFlatL2(dim)
        self.documents = []
        self.request_id = str(uuid.uuid4())

    def add_documents(self, docs):
        """Add documents (EHR passages) to FAISS index."""
        embeddings = embedding_service.encode(docs, convert_to_tensor=True)
        embeddings = embeddings.detach().cpu().numpy()
        self.index.add(embeddings)
        self.documents.extend(docs)

    def retrieve(self, query: str, request_id: str = ""):
        """Retrieve top passages for a query."""
        if len(self.documents) == 0:
            # No docs loaded yet
            return []

        embedding = embedding_service.encode([query], convert_to_tensor=True)
        embedding = embedding.detach().cpu().numpy()

        D, I = self.index.search(embedding, k=3)

        results = []
        for idx in I[0]:
            if idx != -1 and idx < len(self.documents):
                results.append(self.documents[idx])

        log_service.log(
            request_id or self.request_id,
            "FAISS",
            query,
            results
        )

        return results

