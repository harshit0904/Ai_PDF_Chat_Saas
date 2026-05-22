import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()


DATABASE_URL = "mysql+pymysql://root:123456@localhost:3307/fastapi_db"


engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine, autoflush = False, autocommit = False)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()    

