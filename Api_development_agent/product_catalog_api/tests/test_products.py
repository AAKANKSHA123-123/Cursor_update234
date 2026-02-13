"""Tests for product endpoints."""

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


def test_create_product(client):
    """Test creating a product."""
    product_data = {
        "name": "Test Product",
        "description": "A test product",
        "price": 29.99,
        "stock_quantity": 100,
        "category": "Electronics"
    }
    response = client.post("/products/", json=product_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == product_data["name"]
    assert data["price"] == product_data["price"]
    assert "id" in data


def test_list_products(client):
    """Test listing products."""
    # Create a product first
    product_data = {
        "name": "Test Product",
        "price": 29.99,
        "stock_quantity": 10
    }
    client.post("/products/", json=product_data)
    
    # List products
    response = client.get("/products/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_product(client):
    """Test getting a specific product."""
    # Create a product first
    product_data = {
        "name": "Test Product",
        "price": 29.99,
        "stock_quantity": 10
    }
    create_response = client.post("/products/", json=product_data)
    product_id = create_response.json()["id"]
    
    # Get the product
    response = client.get(f"/products/{product_id}")
    assert response.status_code == 200
    assert response.json()["id"] == product_id


def test_get_product_not_found(client):
    """Test getting a non-existent product."""
    response = client.get("/products/999")
    assert response.status_code == 404


def test_update_product(client):
    """Test updating a product."""
    # Create a product first
    product_data = {
        "name": "Test Product",
        "price": 29.99,
        "stock_quantity": 10
    }
    create_response = client.post("/products/", json=product_data)
    product_id = create_response.json()["id"]
    
    # Update the product
    update_data = {
        "name": "Updated Product",
        "price": 39.99
    }
    response = client.put(f"/products/{product_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["name"] == update_data["name"]
    assert response.json()["price"] == update_data["price"]


def test_update_product_not_found(client):
    """Test updating a non-existent product."""
    update_data = {"name": "Updated Product"}
    response = client.put("/products/999", json=update_data)
    assert response.status_code == 404


def test_delete_product(client):
    """Test deleting a product."""
    # Create a product first
    product_data = {
        "name": "Test Product",
        "price": 29.99,
        "stock_quantity": 10
    }
    create_response = client.post("/products/", json=product_data)
    product_id = create_response.json()["id"]
    
    # Delete the product
    response = client.delete(f"/products/{product_id}")
    assert response.status_code == 204
    
    # Verify it's deleted
    get_response = client.get(f"/products/{product_id}")
    assert get_response.status_code == 404


def test_delete_product_not_found(client):
    """Test deleting a non-existent product."""
    response = client.delete("/products/999")
    assert response.status_code == 404


def test_create_product_validation(client):
    """Test product validation."""
    # Test with invalid price (negative)
    invalid_data = {
        "name": "Test Product",
        "price": -10,
        "stock_quantity": 10
    }
    response = client.post("/products/", json=invalid_data)
    assert response.status_code == 422  # Validation error
    
    # Test with empty name
    invalid_data = {
        "name": "",
        "price": 29.99,
        "stock_quantity": 10
    }
    response = client.post("/products/", json=invalid_data)
    assert response.status_code == 422
