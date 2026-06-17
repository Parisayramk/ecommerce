import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
import urllib.parse
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "midlevel_ecommerce")

_DB_USER = urllib.parse.quote_plus(DB_USER or "")
_DB_PASSWORD = urllib.parse.quote_plus(DB_PASSWORD or "")
SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://{_DB_USER}:{_DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"
)

engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
