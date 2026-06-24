from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import text

from .database import SessionLocal

app = FastAPI(title="Journal Prompt Generator")


@app.get("/health")
def health():
    try:
        db = SessionLocal()
        try:
            db.execute(text("SELECT 1"))
        finally:
            db.close()
        return {"status": "ok", "database": "connected"}
    except Exception:
        return JSONResponse(
            status_code=503,
            content={"status": "error", "database": "unreachable"},
        )
