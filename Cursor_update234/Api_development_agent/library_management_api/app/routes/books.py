"""Book routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate, BookResponse

router = APIRouter(prefix="/books", tags=["books"])


@router.get("/", response_model=List[BookResponse], status_code=status.HTTP_200_OK)
async def list_books(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
) -> List[BookResponse]:
    """
    List all books.
    
    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of books
    """
    books = db.query(Book).offset(skip).limit(limit).all()
    return books


@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def create_book(
    book: BookCreate,
    db: Session = Depends(get_db)
) -> BookResponse:
    """
    Create a new book.
    
    Args:
        book: Book data
        db: Database session
        
    Returns:
        Created book
        
    Raises:
        HTTPException: If book creation fails
    """
    try:
        # Check if ISBN already exists
        existing_book = db.query(Book).filter(Book.isbn == book.isbn).first()
        if existing_book:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Book with ISBN {book.isbn} already exists"
            )
        
        db_book = Book(**book.model_dump())
        db.add(db_book)
        db.commit()
        db.refresh(db_book)
        return db_book
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create book: {str(e)}"
        )


@router.get("/{book_id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
async def get_book(
    book_id: int,
    db: Session = Depends(get_db)
) -> BookResponse:
    """
    Get a specific book by ID.
    
    Args:
        book_id: Book ID
        db: Database session
        
    Returns:
        Book details
        
    Raises:
        HTTPException: If book not found
    """
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with ID {book_id} not found"
        )
    return book


@router.put("/{book_id}", response_model=BookResponse, status_code=status.HTTP_200_OK)
async def update_book(
    book_id: int,
    book_update: BookUpdate,
    db: Session = Depends(get_db)
) -> BookResponse:
    """
    Update a book.
    
    Args:
        book_id: Book ID
        book_update: Updated book data
        db: Database session
        
    Returns:
        Updated book
        
    Raises:
        HTTPException: If book not found or update fails
    """
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with ID {book_id} not found"
        )
    
    try:
        # Check ISBN uniqueness if being updated
        if book_update.isbn and book_update.isbn != db_book.isbn:
            existing_book = db.query(Book).filter(Book.isbn == book_update.isbn).first()
            if existing_book:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Book with ISBN {book_update.isbn} already exists"
                )
        
        update_data = book_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_book, field, value)
        
        db.commit()
        db.refresh(db_book)
        return db_book
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update book: {str(e)}"
        )


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    book_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a book.
    
    Args:
        book_id: Book ID
        db: Database session
        
    Raises:
        HTTPException: If book not found or deletion fails
    """
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with ID {book_id} not found"
        )
    
    try:
        db.delete(db_book)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to delete book: {str(e)}"
        )
