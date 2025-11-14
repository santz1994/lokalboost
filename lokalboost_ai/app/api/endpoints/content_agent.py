from fastapi import APIRouter, HTTPException
from app.schemas.content import (
    ContentInput,
    ContentGenerationResponse,
    ContentOutput,
)
from app.agents.agent_content_creator import content_agent
from app.worker.tasks.content_tasks import generate_social_content_task

router = APIRouter()


@router.post("/generate", response_model=ContentGenerationResponse)
async def generate_social_content(content_data: ContentInput):
    """
    Endpoint untuk menghasilkan draf konten media sosial
    
    Mode: Synchronous (langsung return hasil)
    Cocok untuk MVP dan testing
    """
    try:
        result = content_agent.generate_content(content_data)
        
        return ContentGenerationResponse(
            success=True,
            data=result,
            message="Draf konten berhasil dibuat untuk semua platform",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-async")
async def generate_social_content_async(content_data: ContentInput):
    """
    Endpoint untuk menghasilkan draf konten (async)
    
    Mode: Asynchronous (kirim ke queue, return task_id)
    Cocok untuk production dengan volume tinggi
    """
    try:
        task = generate_social_content_task.delay(content_data.dict())
        
        return {
            "success": True,
            "task_id": task.id,
            "message": "Task sedang diproses. Cek status dengan task_id",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/task/{task_id}")
async def get_task_status(task_id: str):
    """
    Endpoint untuk mengecek status task async
    """
    from app.worker.celery_app import celery_app
    
    task = celery_app.AsyncResult(task_id)
    
    if task.ready():
        return {
            "status": "completed",
            "result": task.result,
        }
    else:
        return {
            "status": "processing",
            "task_id": task_id,
        }
