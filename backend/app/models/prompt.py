from datetime import datetime, timezone
from typing import TYPE_CHECKING, List

import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base

if TYPE_CHECKING:
    from .category import Category
    from .interaction import Interaction


class Prompt(Base):
    __tablename__ = "prompts"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True)
    text: Mapped[str] = mapped_column(sa.Text, nullable=False)
    category_id: Mapped[int] = mapped_column(
        sa.Integer, sa.ForeignKey("categories.id"), nullable=False
    )
    is_active: Mapped[bool] = mapped_column(sa.Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(
        sa.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    category: Mapped["Category"] = relationship("Category", back_populates="prompts")
    interactions: Mapped[List["Interaction"]] = relationship("Interaction", back_populates="prompt")
