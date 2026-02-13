"""Tests for borrowing endpoints."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import date

from app.main import app
from app.database import Base, get_db

# Test database (in-memory SQLite)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """Create a test database session."""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """Create a test client."""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def sample_book(client):
    """Create a sample book for testing."""
    book_data = {
        "title": "Test Book",
        "author": "Test Author",
        "isbn": "978-0-123456-78-9",
        "available_copies": 5
    }
    response = client.post("/books/", json=book_data)
    return response.json()


@pytest.fixture(scope="function")
def sample_member(client):
    """Create a sample member for testing."""
    member_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "membership_date": str(date.today())
    }
    response = client.post("/members/", json=member_data)
    return response.json()


def test_borrow_book(client, sample_book, sample_member):
    """Test borrowing a book."""
    borrowing_data = {
        "book_id": sample_book["id"],
        "member_id": sample_member["id"]
    }
    response = client.post("/borrowing/borrow", json=borrowing_data)
    assert response.status_code == 201
    data = response.json()
    assert data["book_id"] == sample_book["id"]
    assert data["member_id"] == sample_member["id"]
    assert data["status"] == "borrowed"
    
    # Verify book available_copies decreased
    book_response = client.get(f"/books/{sample_book['id']}")
    assert book_response.json()["available_copies"] == sample_book["available_copies"] - 1


def test_borrow_book_not_found(client, sample_member):
    """Test borrowing a non-existent book."""
    borrowing_data = {
        "book_id": 999,
        "member_id": sample_member["id"]
    }
    response = client.post("/borrowing/borrow", json=borrowing_data)
    assert response.status_code == 404


def test_borrow_book_no_copies(client, sample_member):
    """Test borrowing a book with no available copies."""
    # Create a book with 0 copies
    book_data = {
        "title": "No Copies Book",
        "author": "Test Author",
        "isbn": "978-0-987654-32-1",
        "available_copies": 0
    }
    book_response = client.post("/books/", json=book_data)
    book_id = book_response.json()["id"]
    
    borrowing_data = {
        "book_id": book_id,
        "member_id": sample_member["id"]
    }
    response = client.post("/borrowing/borrow", json=borrowing_data)
    assert response.status_code == 400


def test_return_book(client, sample_book, sample_member):
    """Test returning a book."""
    # Borrow a book first
    borrowing_data = {
        "book_id": sample_book["id"],
        "member_id": sample_member["id"]
    }
    borrow_response = client.post("/borrowing/borrow", json=borrowing_data)
    borrowing_id = borrow_response.json()["id"]
    
    # Return the book
    response = client.put(f"/borrowing/return/{borrowing_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "returned"
    assert data["return_date"] is not None
    
    # Verify book available_copies increased
    book_response = client.get(f"/books/{sample_book['id']}")
    assert book_response.json()["available_copies"] == sample_book["available_copies"]


def test_get_books_by_member(client, sample_book, sample_member):
    """Test getting all books borrowed by a member."""
    # Borrow a book first
    borrowing_data = {
        "book_id": sample_book["id"],
        "member_id": sample_member["id"]
    }
    client.post("/borrowing/borrow", json=borrowing_data)
    
    # Get books by member
    response = client.get(f"/borrowing/member/{sample_member['id']}/books")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_members_by_book(client, sample_book, sample_member):
    """Test getting all members who borrowed a specific book."""
    # Borrow a book first
    borrowing_data = {
        "book_id": sample_book["id"],
        "member_id": sample_member["id"]
    }
    client.post("/borrowing/borrow", json=borrowing_data)
    
    # Get members by book
    response = client.get(f"/borrowing/book/{sample_book['id']}/members")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_list_borrowing_records(client, sample_book, sample_member):
    """Test listing all borrowing records."""
    # Borrow a book first
    borrowing_data = {
        "book_id": sample_book["id"],
        "member_id": sample_member["id"]
    }
    client.post("/borrowing/borrow", json=borrowing_data)
    
    # List borrowing records
    response = client.get("/borrowing/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0
