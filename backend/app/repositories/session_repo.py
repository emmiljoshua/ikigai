import uuid

from sqlalchemy.orm import Session as DBSession

from ..models import Session


def get_session_by_token(db: DBSession, token: str) -> Session | None:
    return db.query(Session).filter(Session.token == token).first()


def create_session(db: DBSession, skips_remaining: int) -> Session:
    session = Session(token=str(uuid.uuid4()), skips_remaining=skips_remaining)
    db.add(session)
    db.commit()
    db.refresh(session)
    return session
