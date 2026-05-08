import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Docker Compose сам прокидывает DATABASE_URL через переменные среды
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:superpassword@db:5432/ecommerce_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()