from app.worker.celery_app import celery_app
from app.agents.agent_review_responder import review_agent
from app.schemas.review import ReviewInput


@celery_app.task(name="tasks.generate_review_reply")
def generate_review_reply_task(review_data: dict) -> dict:
    """
    Background task untuk menghasilkan draf balasan ulasan
    
    Args:
        review_data: Dictionary dengan keys: business_name, reviewer_name,
                     rating, review_text
    
    Returns:
        Dictionary dengan sentiment, keywords, draft_reply
    """
    try:
        # Validasi input
        review_input = ReviewInput(**review_data)
        
        # Generate reply menggunakan agent
        result = review_agent.generate_reply(review_input)
        
        return {
            "success": True,
            "data": {
                "sentiment": result.sentiment,
                "keywords": result.keywords,
                "draft_reply": result.draft_reply,
            },
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


@celery_app.task(name="tasks.check_new_reviews")
def check_new_reviews_task(business_id: int) -> dict:
    """
    Background task untuk memeriksa ulasan baru dari Google Business
    
    Args:
        business_id: ID bisnis di database
    
    Returns:
        Dictionary dengan status dan jumlah ulasan baru
    """
    # TODO: Implementasi integrasi dengan Google Business API
    # Untuk MVP, ini akan diimplementasikan setelah OAuth setup
    return {
        "success": True,
        "message": "Feature coming soon",
        "business_id": business_id,
    }
