from typing import Any

from sqlalchemy import String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.models import BaseModel


class SystemSettings(BaseModel):
    __tablename__ = "system_settings"

    key: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    value: Mapped[Any] = mapped_column(JSONB, nullable=False)

    description: Mapped[str | None] = mapped_column(Text, nullable=True)
