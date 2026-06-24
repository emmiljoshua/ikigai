from fastapi import Request
from sqlalchemy.orm import Session as DBSession

from .config import settings
from .database import SessionLocal
from .models import Session
from .repositories.session_repo import create_session, get_session_by_token


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_or_create_session(request: Request, db: DBSession = None) -> Session:
    """Reuse an existing session when the token is known; otherwise create a new one.

    This is intentionally different from POST /api/sessions, which always creates
    a new session. This dependency is for routes that need *a* session to exist —
    pick up the one the browser already has, or hand out a fresh one silently.
    """
    if db is None:
        db = next(get_db())

    token = request.headers.get("X-Session-Token")
    if token:
        session = get_session_by_token(db, token)
        if session:
            return session

    # No header or unknown token — create fresh with the configured budget.
    return create_session(db, skips_remaining=settings.SKIP_BUDGET)
