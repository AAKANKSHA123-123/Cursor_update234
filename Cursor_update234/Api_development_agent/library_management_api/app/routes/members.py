"""Member routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.member import Member
from app.schemas.member import MemberCreate, MemberUpdate, MemberResponse

router = APIRouter(prefix="/members", tags=["members"])


@router.get("/", response_model=List[MemberResponse], status_code=status.HTTP_200_OK)
async def list_members(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
) -> List[MemberResponse]:
    """
    List all members.
    
    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of members
    """
    members = db.query(Member).offset(skip).limit(limit).all()
    return members


@router.post("/", response_model=MemberResponse, status_code=status.HTTP_201_CREATED)
async def create_member(
    member: MemberCreate,
    db: Session = Depends(get_db)
) -> MemberResponse:
    """
    Create a new member.
    
    Args:
        member: Member data
        db: Database session
        
    Returns:
        Created member
        
    Raises:
        HTTPException: If member creation fails
    """
    try:
        # Check if email already exists
        existing_member = db.query(Member).filter(Member.email == member.email).first()
        if existing_member:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Member with email {member.email} already exists"
            )
        
        db_member = Member(**member.model_dump())
        db.add(db_member)
        db.commit()
        db.refresh(db_member)
        return db_member
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create member: {str(e)}"
        )


@router.get("/{member_id}", response_model=MemberResponse, status_code=status.HTTP_200_OK)
async def get_member(
    member_id: int,
    db: Session = Depends(get_db)
) -> MemberResponse:
    """
    Get a specific member by ID.
    
    Args:
        member_id: Member ID
        db: Database session
        
    Returns:
        Member details
        
    Raises:
        HTTPException: If member not found
    """
    member = db.query(Member).filter(Member.id == member_id).first()
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Member with ID {member_id} not found"
        )
    return member


@router.put("/{member_id}", response_model=MemberResponse, status_code=status.HTTP_200_OK)
async def update_member(
    member_id: int,
    member_update: MemberUpdate,
    db: Session = Depends(get_db)
) -> MemberResponse:
    """
    Update a member.
    
    Args:
        member_id: Member ID
        member_update: Updated member data
        db: Database session
        
    Returns:
        Updated member
        
    Raises:
        HTTPException: If member not found or update fails
    """
    db_member = db.query(Member).filter(Member.id == member_id).first()
    if not db_member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Member with ID {member_id} not found"
        )
    
    try:
        # Check email uniqueness if being updated
        if member_update.email and member_update.email != db_member.email:
            existing_member = db.query(Member).filter(Member.email == member_update.email).first()
            if existing_member:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Member with email {member_update.email} already exists"
                )
        
        update_data = member_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_member, field, value)
        
        db.commit()
        db.refresh(db_member)
        return db_member
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update member: {str(e)}"
        )


@router.delete("/{member_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_member(
    member_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a member.
    
    Args:
        member_id: Member ID
        db: Database session
        
    Raises:
        HTTPException: If member not found or deletion fails
    """
    db_member = db.query(Member).filter(Member.id == member_id).first()
    if not db_member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Member with ID {member_id} not found"
        )
    
    try:
        db.delete(db_member)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to delete member: {str(e)}"
        )
