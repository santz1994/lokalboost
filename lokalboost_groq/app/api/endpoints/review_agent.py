from fastapi import APIRouter, HTTPException
from app.schemas.review import (
    ReviewInput,
    ReviewReplyResponse,
    ReviewOutput,
)
from app.agents.agent_review_responder import review_agent
from app.worker.tasks.review_tasks import generate_review_reply_task

router = APIRouter()


@router.post("/generate", response_model=ReviewReplyResponse)
async def generate_review_reply(review_data: ReviewInput):
    """
    Endpoint untuk menghasilkan draf balasan ulasan
    
    Mode: Synchronous (langsung return hasil)
    Cocok untuk MVP dan testing
    """
    try:
        result = review_agent.generate_reply(review_data)
        
        return ReviewReplyResponse(
            success=True,
            data=result,
            message="Draf balasan berhasil dibuat",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-async")
async def generate_review_reply_async(review_data: ReviewInput):
    """
    Endpoint untuk menghasilkan draf balasan ulasan (async)
    
    Mode: Asynchronous (kirim ke queue, return task_id)
    Cocok untuk production dengan volume tinggi
    """
    try:
        task = generate_review_reply_task.delay(review_data.dict())
        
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
