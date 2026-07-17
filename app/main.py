from typing import Any, List

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.database import get_db, init_db
from app.models import ChatMessage, Conversation
from app.schemas import ConversationCreate, ConversationRead, MessageCreate, MessageRead

load_dotenv()

app = FastAPI(title="Simple FastAPI AI Chatbot Backend", version="0.1.0")


@app.on_event("startup")
def startup_event() -> None:
    init_db()


@app.get("/")
def read_root() -> dict[str, Any]:
    return {"message": "FastAPI AI Chatbot Backend is running"}


@app.get("/health/db")
def health_db() -> dict[str, Any]:
    from app.database import engine

    if engine is None:
        return {"status": "pending", "database": "DATABASE_URL not configured"}

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "ok", "database": "reachable"}
    except SQLAlchemyError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
