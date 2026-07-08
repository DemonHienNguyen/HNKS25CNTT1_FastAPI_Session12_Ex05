from sqlalchemy import create_engine
from fastapi import Depends
from sqlalchemy.orm import Session,sessionmaker, declarative_base
from typing import Annotated

DATABASE_URL = "mysql+pymysql://root:12345678@127.0.0.1:3306/supermarket_db"

engine = create_engine(DATABASE_URL)

Base = declarative_base()

SessionLocal = sessionmaker(autoflush=False, autocommit = False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db 
    finally:
        db.close()
        
data_base = Annotated[Session, Depends(get_db)]

