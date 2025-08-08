from typing import Union
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import DeclarativeBase
from datetime import datetime
from pydantic import BaseModel
from sqlalchemy.dialects.mysql import JSON
class Base(DeclarativeBase):
    pass

class News(Base):
    __tablename__ = "news"
    
    id = Column(Integer, primary_key=True)
    source = Column(JSON, nullable=True)
    author = Column(String(255), nullable=True)
    title = Column(String(255), nullable=True)
    description = Column(String(1000))
    url = Column(String(255), nullable=True)
    urlToImage = Column(String(255), nullable=True)
    content = Column(String(1000), nullable=True)
    published_at = Column(DateTime, nullable=True)
    def __repr__(self):
        return f"<News(id={self.id}, title={self.title}, source_name={self.source_name}, published_at={self.published_at})>"

class Source(BaseModel):
    id: Union[str, None] = None
    name: Union[str, None] = None

class NewsOut(BaseModel):
    source: Source
    title: Union[str, None] = None
    description: Union[str, None] = None
    url: Union[str, None] = None
    published_at: Union[datetime, None] = None
 
