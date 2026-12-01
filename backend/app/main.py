from fastapi import FastAPI
from sqlalchemy import create_engine, text

from app.config import settings

app = FastAPI(title=" OXU Digital API")
engine = create_engine(settings.database_url)

@app.get("/api/health")
def health():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}