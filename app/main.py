from fastapi import FastAPI
from app.routes import upload

app = FastAPI(title="RAG App")

app.include_router(upload.router)