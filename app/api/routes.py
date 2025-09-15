from fastapi import APIRouter
from .schemas import QueryRequest, QueryResponse
from ..agent.assistant import run_agent

router = APIRouter()

@router.post("/query", response_model=QueryResponse)
async def query_agent(request: QueryRequest):
    result = await run_agent(request.query)
    return result
