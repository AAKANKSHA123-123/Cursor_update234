"""Member Pydantic schemas."""

from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime, date


class MemberBase(BaseModel):
    """Base member schema."""

    name: str = Field(..., min_length=1, max_length=100, description="Member name")
    email: EmailStr = Field(..., description="Member email address")
    membership_date: date = Field(..., description="Membership start date")


class MemberCreate(MemberBase):
    """Schema for creating a member."""

    pass


class MemberUpdate(BaseModel):
    """Schema for updating a member."""

    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    membership_date: Optional[date] = None


class MemberResponse(MemberBase):
    """Schema for member response."""

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        """Pydantic config."""

        from_attributes = True
