

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-baa91b82a9e347d1986aaa1ae5c20af7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2MzY3MDEsInAiOnsicm9hIjp7Im5zIjpbImNjY2Q5OWNmLWVhOWMtNGNmYy05MjFjLWMxYzU5ZTczZGRmOCJdfSwicnciOnsibnMiOlsiY2NjZDk5Y2YtZWE5Yy00Y2ZjLTkyMWMtYzFjNTllNzNkZGY4Il19fSwicmlkIjoiOTBhMjk5NjktM2E4ZC00MWZhLTgxYjAtNTEzNGE3ZDFiOWMxIn0.ZM_SQSruAN-uvXxfK7v-UuUrPTOndND1L1kqZ9366D1VrpCqPsvlE1iYHdQ7QQlVXmwQBMoTUUQBkk5_Hl_dAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

