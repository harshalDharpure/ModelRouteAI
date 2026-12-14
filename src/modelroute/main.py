"""Local experimental FastAPI gateway. Not suitable for public exposure."""
from contextlib import asynccontextmanager
import httpx
from fastapi import FastAPI
from .api.chat import router as chat_router

def create_app(transport=None):
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        async with httpx.AsyncClient(transport=transport, timeout=60, follow_redirects=False, trust_env=False) as client:
            app.state.provider_client = client
            yield

    app = FastAPI(title='ModelRouteAI local gateway', lifespan=lifespan)
    app.include_router(chat_router)

    @app.get('/health/live')
    async def live():
        return {'status': 'alive'}

    return app

app = create_app()
