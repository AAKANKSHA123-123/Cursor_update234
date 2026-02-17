"""Borrowing record database model."""

from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from app.database import Base


class BorrowingStatus(str, enum.Enum):
    """Borrowing status enum."""

    BORROWED = "borrowed"
    RETURNED = "returned"


class BorrowingRecord(Base):
    """Borrowing record model."""

    __tablename__ = "borrowing_records"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False, index=True)
    member_id = Column(Integer, ForeignKey("members.id"), nullable=False, index=True)
    borrow_date = Column(Date, nullable=False)
    return_date = Column(Date, nullable=True)
    status = Column(Enum(BorrowingStatus), nullable=False, default=BorrowingStatus.BORROWED, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    book = relationship("Book", back_populates="borrowing_records")
    member = relationship("Member", back_populates="borrowing_records")

    def __repr__(self) -> str:
        return f"<BorrowingRecord(id={self.id}, book_id={self.book_id}, member_id={self.member_id}, status='{self.status}')>"
