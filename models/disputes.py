from sqlalchemy import Column, Integer, String, Enum as SQLEnum, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from enum import Enum
from datetime import datetime


class DisputeStatus(str, Enum):
    OPEN = "open"
    RESOLVED = "resolved"
    REJECTED = "rejected"


class Dispute(Base):
    __tablename__ = "disputes"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id", ondelete="CASCADE"), nullable=False)

    reason = Column(String, nullable=False)
    status = Column(SQLEnum(DisputeStatus), default=DisputeStatus.OPEN, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    order = relationship("Order", back_populates="dispute")
    messages = relationship(
        "DisputeMessage",
        back_populates="dispute",
        cascade="all, delete-orphan"
    )


class DisputeMessageSender(str, Enum):
    BUYER = "buyer"
    SELLER = "seller"
    ADMIN = "admin"


class DisputeMessage(Base):
    __tablename__ = "dispute_messages"

    id = Column(Integer, primary_key=True, index=True)
    dispute_id = Column(Integer, ForeignKey("disputes.id", ondelete="CASCADE"), nullable=False)

    sender = Column(SQLEnum(DisputeMessageSender), nullable=False) 
    message = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    dispute = relationship(Dispute, back_populates="messages")