"""Tests for book endpoints."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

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


def test_root_endpoint(client):
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_check(client):
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_book(client):
    """Test creating a book."""
    book_data = {
        "title": "Test Book",
        "author": "Test Author",
        "isbn": "978-0-123456-78-9",
        "available_copies": 5
    }
    response = client.post("/books/", json=book_data)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == book_data["title"]
    assert data["author"] == book_data["author"]
    assert "id" in data


def test_list_books(client):
    """Test listing books."""
    # Create a book first
    book_data = {
        "title": "Test Book",
        "author": "Test Author",
        "isbn": "978-0-123456-78-9",
        "available_copies": 5
    }
    client.post("/books/", json=book_data)
    
    # List books
    response = client.get("/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_book(client):
    """Test getting a specific book."""
    # Create a book first
    book_data = {
        "title": "Test Book",
        "author": "Test Author",
        "isbn": "978-0-123456-78-9",
        "available_copies": 5
    }
    create_response = client.post("/books/", json=book_data)
    book_id = create_response.json()["id"]
    
    # Get the book
    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200
    assert response.json()["id"] == book_id


def test_get_book_not_found(client):
    """Test getting a non-existent book."""
    response = client.get("/books/999")
    assert response.status_code == 404


def test_update_book(client):
    """Test updating a book."""
    # Create a book first
    book_data = {
        "title": "Test Book",
        "author": "Test Author",
        "isbn": "978-0-123456-78-9",
        "available_copies": 5
    }
    create_response = client.post("/books/", json=book_data)
    book_id = create_response.json()["id"]
    
    # Update the book
    update_data = {
        "title": "Updated Book",
        "available_copies": 10
    }
    response = client.put(f"/books/{book_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["title"] == update_data["title"]
    assert response.json()["available_copies"] == update_data["available_copies"]


def test_delete_book(client):
    """Test deleting a book."""
    # Create a book first
    book_data = {
        "title": "Test Book",
        "author": "Test Author",
        "isbn": "978-0-123456-78-9",
        "available_copies": 5
    }
    create_response = client.post("/books/", json=book_data)
    book_id = create_response.json()["id"]
    
    # Delete the book
    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 204
    
    # Verify it's deleted
    get_response = client.get(f"/books/{book_id}")
    assert get_response.status_code == 404


def test_create_book_duplicate_isbn(client):
    """Test creating a book with duplicate ISBN."""
    book_data = {
        "title": "Test Book",
        "author": "Test Author",
        "isbn": "978-0-123456-78-9",
        "available_copies": 5
    }
    client.post("/books/", json=book_data)
    
    # Try to create another book with same ISBN
    response = client.post("/books/", json=book_data)
    assert response.status_code == 400
