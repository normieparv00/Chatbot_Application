import os
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

app = FastAPI(title="Simple FastAPI AI Chatbot Backend", version="0.1.0")

@app.get("/")
def read_root():
    return {"message": "FastAPI AI Chatbot Backend is running"}

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "environment": os.getenv("APP_ENV", "development"),
    }
