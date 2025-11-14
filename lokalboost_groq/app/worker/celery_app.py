from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "lokalboost_worker",
    broker=f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}/0",
    backend=f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}/0",
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Jakarta",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=300,
    result_expires=3600,
)

celery_app.autodiscover_tasks(["app.worker.tasks"])
