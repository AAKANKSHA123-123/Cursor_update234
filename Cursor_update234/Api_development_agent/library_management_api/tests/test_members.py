"""Tests for member endpoints."""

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


def test_create_member(client):
    """Test creating a member."""
    member_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "membership_date": str(date.today())
    }
    response = client.post("/members/", json=member_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == member_data["name"]
    assert data["email"] == member_data["email"]
    assert "id" in data


def test_list_members(client):
    """Test listing members."""
    # Create a member first
    member_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "membership_date": str(date.today())
    }
    client.post("/members/", json=member_data)
    
    # List members
    response = client.get("/members/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_member(client):
    """Test getting a specific member."""
    # Create a member first
    member_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "membership_date": str(date.today())
    }
    create_response = client.post("/members/", json=member_data)
    member_id = create_response.json()["id"]
    
    # Get the member
    response = client.get(f"/members/{member_id}")
    assert response.status_code == 200
    assert response.json()["id"] == member_id


def test_get_member_not_found(client):
    """Test getting a non-existent member."""
    response = client.get("/members/999")
    assert response.status_code == 404


def test_update_member(client):
    """Test updating a member."""
    # Create a member first
    member_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "membership_date": str(date.today())
    }
    create_response = client.post("/members/", json=member_data)
    member_id = create_response.json()["id"]
    
    # Update the member
    update_data = {
        "name": "Jane Doe"
    }
    response = client.put(f"/members/{member_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["name"] == update_data["name"]


def test_delete_member(client):
    """Test deleting a member."""
    # Create a member first
    member_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "membership_date": str(date.today())
    }
    create_response = client.post("/members/", json=member_data)
    member_id = create_response.json()["id"]
    
    # Delete the member
    response = client.delete(f"/members/{member_id}")
    assert response.status_code == 204
    
    # Verify it's deleted
    get_response = client.get(f"/members/{member_id}")
    assert get_response.status_code == 404


def test_create_member_duplicate_email(client):
    """Test creating a member with duplicate email."""
    member_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "membership_date": str(date.today())
    }
    client.post("/members/", json=member_data)
    
    # Try to create another member with same email
    response = client.post("/members/", json=member_data)
    assert response.status_code == 400
