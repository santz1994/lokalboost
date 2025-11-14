from fastapi import APIRouter
from app.api.endpoints import review_agent, content_agent, ai_config

api_router = APIRouter()

api_router.include_router(
    review_agent.router,
    prefix="/reviews",
    tags=["Review Agent"],
)

api_router.include_router(
    content_agent.router,
    prefix="/content",
    tags=["Content Agent"],
)

api_router.include_router(
    ai_config.router,
    prefix="/ai",
    tags=["AI Configuration"],
)
