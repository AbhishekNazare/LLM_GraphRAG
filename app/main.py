from fastapi import FastAPI
from .api import routes
from app.retrievers.text_retriever import FAISSRetriever

ehr_retriever = FAISSRetriever()
ehr_retriever.add_documents([
    "Patients with diabetes are more prone to periodontal disease.",
    "Standard treatment for periodontal disease includes scaling and root planing.",
    "Diabetic patients may require antibiotic therapy for severe gum infections."
])


app = FastAPI(title="Agentic GraphRAG API")

# include routes
app.include_router(routes.router)

@app.get("/health")
def health():
    return {"status": "ok"}