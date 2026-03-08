from sqlalchemy import Boolean, Column, Integer, String, Enum as SQLEnum, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from enum import Enum
from datetime import datetime


class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)

    balance_cents = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="wallet")

    ledger_entries = relationship(
    "LedgerEntry",
    back_populates="wallet",
    cascade="all, delete-orphan"
    )

    payouts = relationship(
        "Payout",
        back_populates="wallet",
        cascade="all, delete-orphan"
    )

    
class LedgerEntryType(str, Enum):
    CREDIT = "credit"
    DEBIT = "debit"


class LedgerEntry(Base):
    __tablename__ = "ledger_entries"

    id = Column(Integer, primary_key=True, index=True)
    wallet_id = Column(Integer, ForeignKey("wallets.id", ondelete="CASCADE"), nullable=False)

    amount_cents = Column(Integer, nullable=False)
    type = Column(SQLEnum(LedgerEntryType), nullable=False, index=True, default=LedgerEntryType.CREDIT) 
    description = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    wallet = relationship(Wallet, back_populates="ledger_entries")


class Payout(Base):
    __tablename__ = "payouts"

    id = Column(Integer, primary_key=True, index=True)
    wallet_id = Column(Integer, ForeignKey("wallets.id", ondelete="CASCADE"), nullable=False)

    amount_cents = Column(Integer, nullable=False)
    status = Column(String, default="pending", nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    wallet = relationship(Wallet, back_populates="payouts")


class SellerBankAccount(Base):
    __tablename__ = "seller_bank_accounts"

    id = Column(Integer, primary_key=True, index=True)
    seller_id = Column(Integer, ForeignKey("seller_profiles.id", ondelete="CASCADE"), unique=True, nullable=False)

    bank_name = Column(String, nullable=False)
    account_holder = Column(String, nullable=False)

    account_number_masked = Column(String, nullable=False)
    iban = Column(String, nullable=True)
    swift = Column(String, nullable=True)

    is_verified = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    seller = relationship("SellerProfile", back_populates="bank_account")