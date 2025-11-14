from fastapi import APIRouter
from app.core.config import settings

router = APIRouter()


@router.get("/status")
async def get_ai_provider_status():
    """
    Cek provider AI yang sedang aktif dan statusnya
    """
    provider = settings.AI_PROVIDER.lower()
    
    status = {
        "current_provider": provider,
        "providers": {
            "mock": {"status": "always_available", "description": "Testing mode"},
            "openai": {"status": "configured" if not settings.OPENAI_API_KEY.startswith("sk-your-") else "not_configured"},
            "groq": {"status": "configured" if not settings.GROQ_API_KEY.startswith("gsk-your-") else "not_configured"},
            "ollama": {"status": "unknown", "description": "Check /api/v1/ai/ollama-status"}
        }
    }
    
    return status


@router.get("/ollama-status")
async def check_ollama_status():
    """
    Cek apakah Ollama berjalan dan model tersedia
    """
    try:
        from app.agents.ollama_provider import ollama_provider
        return ollama_provider.check_connection()
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@router.post("/switch-provider")
async def switch_provider(new_provider: str):
    """
    Switch AI provider (hanya untuk development)
    Pilihan: mock, openai, groq, ollama
    
    NOTE: Untuk production, ubah di .env file
    """
    valid_providers = ["mock", "openai", "groq", "ollama"]
    
    if new_provider.lower() not in valid_providers:
        return {
            "error": f"Invalid provider. Choose from: {', '.join(valid_providers)}"
        }
    
    return {
        "message": "To switch provider, update AI_PROVIDER in .env file",
        "current": settings.AI_PROVIDER,
        "requested": new_provider,
        "note": "Restart docker-compose after updating .env"
    }
