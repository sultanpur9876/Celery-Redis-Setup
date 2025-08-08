from db.main import get_session
from fastapi import FastAPI, Depends
from src.news_api import fetch_top_headlines
from src.models import News, NewsOut 
from sqlalchemy.orm import Session
from typing import List

app = FastAPI()

@app.get("/news")
async def get_news(db: Session = Depends(get_session)):
    
    news_data = await fetch_top_headlines(db)
    
    return {"status": "success", "articles": news_data}

@app.get("/news/db", response_model=List[NewsOut])
async def get_saved_news(db: Session = Depends(get_session)):
    
    return db.query(News).order_by(News.published_at.desc()).all()

