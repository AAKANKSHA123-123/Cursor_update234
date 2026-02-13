"""Borrowing routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from app.database import get_db
from app.models.borrowing import BorrowingRecord, BorrowingStatus
from app.models.book import Book
from app.models.member import Member
from app.schemas.borrowing import BorrowingRecordCreate, BorrowingRecordResponse, BorrowingRecordUpdate

router = APIRouter(prefix="/borrowing", tags=["borrowing"])


@router.post("/borrow", response_model=BorrowingRecordResponse, status_code=status.HTTP_201_CREATED)
async def borrow_book(
    borrowing: BorrowingRecordCreate,
    db: Session = Depends(get_db)
) -> BorrowingRecordResponse:
    """
    Borrow a book.
    
    Args:
        borrowing: Borrowing record data
        db: Database session
        
    Returns:
        Created borrowing record
        
    Raises:
        HTTPException: If book or member not found, or book not available
    """
    # Check if book exists
    book = db.query(Book).filter(Book.id == borrowing.book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with ID {borrowing.book_id} not found"
        )
    
    # Check if member exists
    member = db.query(Member).filter(Member.id == borrowing.member_id).first()
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Member with ID {borrowing.member_id} not found"
        )
    
    # Check if book is available
    if book.available_copies <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Book is not available (no copies left)"
        )
    
    # Check if member already has this book borrowed
    existing_borrowing = db.query(BorrowingRecord).filter(
        BorrowingRecord.book_id == borrowing.book_id,
        BorrowingRecord.member_id == borrowing.member_id,
        BorrowingRecord.status == BorrowingStatus.BORROWED
    ).first()
    
    if existing_borrowing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Member already has this book borrowed"
        )
    
    try:
        borrow_date = borrowing.borrow_date if borrowing.borrow_date else date.today()
        
        db_borrowing = BorrowingRecord(
            book_id=borrowing.book_id,
            member_id=borrowing.member_id,
            borrow_date=borrow_date,
            status=BorrowingStatus.BORROWED
        )
        
        # Decrease available copies
        book.available_copies -= 1
        
        db.add(db_borrowing)
        db.commit()
        db.refresh(db_borrowing)
        return db_borrowing
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to borrow book: {str(e)}"
        )


@router.put("/return/{borrowing_id}", response_model=BorrowingRecordResponse, status_code=status.HTTP_200_OK)
async def return_book(
    borrowing_id: int,
    borrowing_update: BorrowingRecordUpdate = None,
    db: Session = Depends(get_db)
) -> BorrowingRecordResponse:
    """
    Return a book.
    
    Args:
        borrowing_id: Borrowing record ID
        borrowing_update: Optional return date
        db: Database session
        
    Returns:
        Updated borrowing record
        
    Raises:
        HTTPException: If borrowing record not found or already returned
    """
    db_borrowing = db.query(BorrowingRecord).filter(BorrowingRecord.id == borrowing_id).first()
    if not db_borrowing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Borrowing record with ID {borrowing_id} not found"
        )
    
    if db_borrowing.status == BorrowingStatus.RETURNED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Book has already been returned"
        )
    
    try:
        # Update borrowing record
        db_borrowing.status = BorrowingStatus.RETURNED
        db_borrowing.return_date = borrowing_update.return_date if borrowing_update and borrowing_update.return_date else date.today()
        
        # Increase available copies
        book = db.query(Book).filter(Book.id == db_borrowing.book_id).first()
        if book:
            book.available_copies += 1
        
        db.commit()
        db.refresh(db_borrowing)
        return db_borrowing
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to return book: {str(e)}"
        )


@router.get("/member/{member_id}/books", response_model=List[BorrowingRecordResponse], status_code=status.HTTP_200_OK)
async def get_books_by_member(
    member_id: int,
    db: Session = Depends(get_db)
) -> List[BorrowingRecordResponse]:
    """
    Get all books borrowed by a member.
    
    Args:
        member_id: Member ID
        db: Database session
        
    Returns:
        List of borrowing records for the member
        
    Raises:
        HTTPException: If member not found
    """
    member = db.query(Member).filter(Member.id == member_id).first()
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Member with ID {member_id} not found"
        )
    
    borrowings = db.query(BorrowingRecord).filter(BorrowingRecord.member_id == member_id).all()
    return borrowings


@router.get("/book/{book_id}/members", response_model=List[BorrowingRecordResponse], status_code=status.HTTP_200_OK)
async def get_members_by_book(
    book_id: int,
    db: Session = Depends(get_db)
) -> List[BorrowingRecordResponse]:
    """
    Get all members who borrowed a specific book.
    
    Args:
        book_id: Book ID
        db: Database session
        
    Returns:
        List of borrowing records for the book
        
    Raises:
        HTTPException: If book not found
    """
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with ID {book_id} not found"
        )
    
    borrowings = db.query(BorrowingRecord).filter(BorrowingRecord.book_id == book_id).all()
    return borrowings


@router.get("/", response_model=List[BorrowingRecordResponse], status_code=status.HTTP_200_OK)
async def list_borrowing_records(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
) -> List[BorrowingRecordResponse]:
    """
    List all borrowing records.
    
    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of borrowing records
    """
    borrowings = db.query(BorrowingRecord).offset(skip).limit(limit).all()
    return borrowings
