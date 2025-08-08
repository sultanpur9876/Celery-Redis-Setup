from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import config

DATABASE_URL = config.Config.DATABASE_URL

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
