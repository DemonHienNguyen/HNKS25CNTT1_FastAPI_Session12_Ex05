from database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, DateTime
from datetime import datetime
from sqlalchemy.sql import func
class DiscountModel(Base):
    __tablename__ = "discounts"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    code: Mapped[str] = mapped_column(String(30))
    percent: Mapped[int] = mapped_column(Integer)
    
    is_delete: Mapped[bool] = mapped_column(Boolean, default=False)
    is_activate: Mapped[bool] = mapped_column(Boolean, default=True)
    delete_at: Mapped[datetime | None] = mapped_column(DateTime, server_default=func.now(), nullable=True)


