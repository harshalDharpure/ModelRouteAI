"""Local experimental FastAPI gateway. Not suitable for public exposure."""
from contextlib import asynccontextmanager
import httpx
from fastapi import FastAPI, HTTPException
from .provider import ProviderUnavailable, complete
from .schemas import ChatRequest

OLLAMA_ENDPOINT = 'http://127.0.0.1:11434/v1/chat/completions'

def create_app(transport=None):
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        async with httpx.AsyncClient(transport=transport, timeout=60, follow_redirects=False, trust_env=False) as client:
            app.state.provider_client = client
            yield

    app = FastAPI(title='ModelRouteAI local gateway', lifespan=lifespan)

    @app.get('/health/live')
    async def live():
        return {'status': 'alive'}

    @app.post('/v1/chat/completions')
    async def chat(request: ChatRequest):
        try:
            return await complete(app.state.provider_client, OLLAMA_ENDPOINT, request.model_dump())
        except ProviderUnavailable as error:
            raise HTTPException(status_code=503, detail='Local inference provider unavailable') from error

    return app

app = create_app()
