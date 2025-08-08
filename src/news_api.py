from datetime import datetime
from config import Config
import httpx
from src.models import News

BASE_URL = "https://newsapi.org/v2"

async def fetch_top_headlines(db = None):
    url = f"{BASE_URL}/top-headlines"
    params = {
        "apiKey": Config.NEWS_API_KEY,
        "country":"us",
        "category":"business"
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        response =  response.json()
        saved_articles = []
        
        for article in response.get("articles", []):
            existing = db.query(News).filter(News.title == article.get("title")).first()
            if existing:
                continue
            else:
                db_article = News(
                    source=article.get("source"),
                    author=article.get("author"),
                    title=article.get("title"),
                    description=article.get("description"),
                    url=article.get("url"),
                    urlToImage=article.get("urlToImage"),
                    content=article.get("content"),
                    published_at=datetime.fromisoformat(article.get("publishedAt").replace("Z", "+00:00")) if article.get("publishedAt") else None
                )
                db.add(db_article)
                saved_articles.append(db_article)
            
        db.commit()

        return response

