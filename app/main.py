from fastapi import FastAPI
from .api import routes

app = FastAPI(title="Agentic GraphRAG API")

# include routes
app.include_router(routes.router)

@app.get("/health")
def health():
    return {"status": "ok"}
