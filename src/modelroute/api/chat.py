"""Chat endpoint for the experimental local provider."""
from fastapi import APIRouter, HTTPException, Request
from ..providers.ollama import ProviderUnavailable, complete
from ..schemas import ChatRequest

router = APIRouter()
OLLAMA_ENDPOINT = 'http://127.0.0.1:11434/v1/chat/completions'

@router.post('/v1/chat/completions')
async def chat(payload: ChatRequest, request: Request):
    try:
        return await complete(request.app.state.provider_client, OLLAMA_ENDPOINT, payload.model_dump())
    except ProviderUnavailable as error:
        raise HTTPException(status_code=503, detail='Local inference provider unavailable') from error
