from datetime import datetime, timezone
from typing import TYPE_CHECKING, List

import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base

if TYPE_CHECKING:
    from .interaction import Interaction


class Session(Base):
    __tablename__ = "sessions"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True)
    token: Mapped[str] = mapped_column(sa.String(36), unique=True, nullable=False, index=True)
    skips_remaining: Mapped[int] = mapped_column(sa.Integer, nullable=False, default=2)
    created_at: Mapped[datetime] = mapped_column(
        sa.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    interactions: Mapped[List["Interaction"]] = relationship("Interaction", back_populates="session")
