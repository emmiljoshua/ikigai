from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session as DBSession

from ..config import settings
from ..dependencies import get_db
from ..repositories.session_repo import create_session
from ..schemas.session import SessionResponse

router = APIRouter(prefix="/api/sessions", tags=["sessions"])


@router.post("", response_model=SessionResponse, status_code=201)
def new_session(db: DBSession = Depends(get_db)):
    """Always creates a brand-new session.

    This is intentionally different from the get_or_create_session dependency.
    The frontend calls this once on first visit and persists the returned token
    in localStorage. Subsequent API calls send the token via X-Session-Token.
    """
    return create_session(db, skips_remaining=settings.SKIP_BUDGET)
