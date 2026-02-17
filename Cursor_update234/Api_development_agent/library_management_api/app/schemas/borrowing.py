"""Borrowing record Pydantic schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date
from app.models.borrowing import BorrowingStatus


class BorrowingRecordBase(BaseModel):
    """Base borrowing record schema."""

    book_id: int = Field(..., description="Book ID")
    member_id: int = Field(..., description="Member ID")
    borrow_date: date = Field(..., description="Borrow date")
    return_date: Optional[date] = Field(None, description="Return date")
    status: BorrowingStatus = Field(BorrowingStatus.BORROWED, description="Borrowing status")


class BorrowingRecordCreate(BaseModel):
    """Schema for creating a borrowing record."""

    book_id: int = Field(..., description="Book ID")
    member_id: int = Field(..., description="Member ID")
    borrow_date: Optional[date] = Field(None, description="Borrow date (defaults to today)")


class BorrowingRecordUpdate(BaseModel):
    """Schema for updating a borrowing record."""

    return_date: Optional[date] = Field(None, description="Return date")
    status: Optional[BorrowingStatus] = Field(None, description="Borrowing status")


class BorrowingRecordResponse(BorrowingRecordBase):
    """Schema for borrowing record response."""

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        """Pydantic config."""

        from_attributes = True
