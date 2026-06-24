import enum
from datetime import datetime, timezone
from typing import TYPE_CHECKING

import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base

if TYPE_CHECKING:
    from .session import Session
    from .prompt import Prompt


class InteractionStatus(str, enum.Enum):
    used = "used"
    skipped = "skipped"


class Interaction(Base):
    __tablename__ = "interactions"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True)
    session_id: Mapped[int] = mapped_column(
        sa.Integer, sa.ForeignKey("sessions.id"), nullable=False
    )
    prompt_id: Mapped[int] = mapped_column(
        sa.Integer, sa.ForeignKey("prompts.id"), nullable=False
    )
    status: Mapped[str] = mapped_column(
        sa.Enum(InteractionStatus, native_enum=False), nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        sa.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    session: Mapped["Session"] = relationship("Session", back_populates="interactions")
    prompt: Mapped["Prompt"] = relationship("Prompt", back_populates="interactions")
