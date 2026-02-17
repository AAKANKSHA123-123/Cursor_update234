"""Tests for order endpoints."""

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
def sample_product(client):
    """Create a sample product for testing."""
    product_data = {
        "name": "Test Product",
        "price": 29.99,
        "description": "A test product",
        "stock": 100
    }
    response = client.post("/products/", json=product_data)
    return response.json()


def test_create_order(client, sample_product):
    """Test creating an order."""
    order_data = {
        "order_items": [
            {
                "product_id": sample_product["id"],
                "quantity": 2
            }
        ]
    }
    response = client.post("/orders/", json=order_data)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["total_amount"] > 0
    assert len(data["order_items"]) == 1


def test_create_order_insufficient_stock(client, sample_product):
    """Test creating an order with insufficient stock."""
    order_data = {
        "order_items": [
            {
                "product_id": sample_product["id"],
                "quantity": 1000  # More than available stock
            }
        ]
    }
    response = client.post("/orders/", json=order_data)
    assert response.status_code == 400


def test_list_orders(client, sample_product):
    """Test listing orders."""
    # Create an order first
    order_data = {
        "order_items": [
            {
                "product_id": sample_product["id"],
                "quantity": 2
            }
        ]
    }
    client.post("/orders/", json=order_data)
    
    # List orders
    response = client.get("/orders/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_order(client, sample_product):
    """Test getting a specific order."""
    # Create an order first
    order_data = {
        "order_items": [
            {
                "product_id": sample_product["id"],
                "quantity": 2
            }
        ]
    }
    create_response = client.post("/orders/", json=order_data)
    order_id = create_response.json()["id"]
    
    # Get the order
    response = client.get(f"/orders/{order_id}")
    assert response.status_code == 200
    assert response.json()["id"] == order_id


def test_get_order_not_found(client):
    """Test getting a non-existent order."""
    response = client.get("/orders/999")
    assert response.status_code == 404


def test_update_order(client, sample_product):
    """Test updating an order."""
    # Create an order first
    order_data = {
        "order_items": [
            {
                "product_id": sample_product["id"],
                "quantity": 2
            }
        ]
    }
    create_response = client.post("/orders/", json=order_data)
    order_id = create_response.json()["id"]
    
    # Update the order
    update_data = {
        "status": "processing"
    }
    response = client.put(f"/orders/{order_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["status"] == "processing"


def test_delete_order(client, sample_product):
    """Test deleting an order."""
    # Create an order first
    order_data = {
        "order_items": [
            {
                "product_id": sample_product["id"],
                "quantity": 2
            }
        ]
    }
    create_response = client.post("/orders/", json=order_data)
    order_id = create_response.json()["id"]
    
    # Get initial stock
    product_response = client.get(f"/products/{sample_product['id']}")
    initial_stock = product_response.json()["stock"]
    
    # Delete the order
    response = client.delete(f"/orders/{order_id}")
    assert response.status_code == 204
    
    # Verify stock was restored
    product_response = client.get(f"/products/{sample_product['id']}")
    assert product_response.json()["stock"] == initial_stock + 2
