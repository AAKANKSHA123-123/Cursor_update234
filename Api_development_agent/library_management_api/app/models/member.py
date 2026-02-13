"""Member database model."""

from sqlalchemy import Column, Integer, String, Date, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class Member(Base):
    """Member model."""

    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    email = Column(String(100), nullable=False, unique=True, index=True)
    membership_date = Column(Date, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    borrowing_records = relationship("BorrowingRecord", back_populates="member", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Member(id={self.id}, name='{self.name}', email='{self.email}')>"
