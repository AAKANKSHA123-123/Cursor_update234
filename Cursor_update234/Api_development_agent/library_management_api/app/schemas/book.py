"""Book Pydantic schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date


class BookBase(BaseModel):
    """Base book schema."""

    title: str = Field(..., min_length=1, max_length=200, description="Book title")
    author: str = Field(..., min_length=1, max_length=100, description="Book author")
    isbn: str = Field(..., min_length=10, max_length=20, description="ISBN number")
    published_date: Optional[date] = Field(None, description="Publication date")
    available_copies: int = Field(0, ge=0, description="Number of available copies")


class BookCreate(BookBase):
    """Schema for creating a book."""

    pass


class BookUpdate(BaseModel):
    """Schema for updating a book."""

    title: Optional[str] = Field(None, min_length=1, max_length=200)
    author: Optional[str] = Field(None, min_length=1, max_length=100)
    isbn: Optional[str] = Field(None, min_length=10, max_length=20)
    published_date: Optional[date] = None
    available_copies: Optional[int] = Field(None, ge=0)


class BookResponse(BookBase):
    """Schema for book response."""

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        """Pydantic config."""

        from_attributes = True
