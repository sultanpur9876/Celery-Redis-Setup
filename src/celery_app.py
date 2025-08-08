from celery import Celery
from celery.schedules import crontab
import asyncio
from datetime import datetime
from .news_api import fetch_top_headlines

celery_app = Celery(
    'news_tasks',
    broker='redis://redis:6379/0',
    backend='redis://redis:6379/0'
)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)

celery_app.conf.beat_schedule = {
    'fetch-news-every-minute': {
        'task': 'src.celery_app.fetch_news_task',
        'schedule': crontab(minute='*'),
    },
}

@celery_app.task(name='src.celery_app.fetch_news_task')
def fetch_news_task():
    print("Fetching news headlines...")
    
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        news = loop.run_until_complete(fetch_top_headlines())
        news['fetch_timestamp'] = datetime.utcnow().isoformat()
        return news
    finally:
        loop.close()