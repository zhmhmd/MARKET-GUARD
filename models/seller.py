from sqlalchemy import Boolean, Column, Integer, String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

from models import auth, wallet


class SellerProfile(Base):
    __tablename__ = "seller_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)

    shop_name = Column(String, nullable=False)
    shop_slug = Column(String, unique=True, nullable=False)

    description = Column(String, nullable=True)
    support_email = Column(String, nullable=True)
    support_phone = Column(String, nullable=True)

    rating_avg = Column(Integer, default=0, nullable=False)
    rating_count = Column(Integer, default=0, nullable=False)

    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates="seller_profile")
    bank_account = relationship('SellerBankAccount', back_populates="seller", uselist=False, cascade="all, delete-orphan")
