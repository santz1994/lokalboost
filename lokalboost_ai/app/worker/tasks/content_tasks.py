from app.worker.celery_app import celery_app
from app.agents.agent_content_creator import content_agent
from app.schemas.content import ContentInput


@celery_app.task(name="tasks.generate_social_content")
def generate_social_content_task(content_data: dict) -> dict:
    """
    Background task untuk menghasilkan draf konten media sosial
    
    Args:
        content_data: Dictionary dengan keys: business_name, business_type,
                      business_location, promo_detail, target_audience, tone
    
    Returns:
        Dictionary dengan list drafts untuk berbagai platform
    """
    try:
        # Validasi input
        content_input = ContentInput(**content_data)
        
        # Generate content menggunakan agent
        result = content_agent.generate_content(content_input)
        
        return {
            "success": True,
            "data": {"drafts": [draft.dict() for draft in result.drafts]},
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
