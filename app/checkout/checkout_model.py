from datetime import datetime, timezone
from enum import Enum

from sqlalchemy import Column, Integer, String, Float, DateTime

from app.infra.database import Base

class CheckoutStatus(Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

class Checkout(Base):
    __tablename__ = "checkouts"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    customer_email = Column(String(128), index=True, nullable=False)
    created_at = Column(DateTime, default=datetime.now(timezone.utc), nullable=False)
    payment_id = Column(String(64), nullable=True)
    order_id = Column(String(64), nullable=True)
    status = Column(String(24), default=CheckoutStatus.PENDING.value, nullable=False)
    error = Column(String, nullable=True)
    total_amount = Column(Float, nullable=False)
    