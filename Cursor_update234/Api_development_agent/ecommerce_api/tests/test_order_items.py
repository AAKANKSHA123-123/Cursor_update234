"""Tests for order item endpoints."""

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


@pytest.fixture(scope="function")
def sample_order(client, sample_product):
    """Create a sample order for testing."""
    order_data = {
        "order_items": [
            {
                "product_id": sample_product["id"],
                "quantity": 2
            }
        ]
    }
    response = client.post("/orders/", json=order_data)
    return response.json()


def test_list_order_items(client, sample_order):
    """Test listing order items."""
    response = client.get("/order-items/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_order_items_by_order(client, sample_order):
    """Test getting order items by order ID."""
    response = client.get(f"/order-items/order/{sample_order['id']}")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_order_item(client, sample_order):
    """Test getting a specific order item."""
    order_item_id = sample_order["order_items"][0]["id"]
    response = client.get(f"/order-items/{order_item_id}")
    assert response.status_code == 200
    assert response.json()["id"] == order_item_id


def test_get_order_item_not_found(client):
    """Test getting a non-existent order item."""
    response = client.get("/order-items/999")
    assert response.status_code == 404


def test_update_order_item(client, sample_order, sample_product):
    """Test updating an order item."""
    order_item_id = sample_order["order_items"][0]["id"]
    
    # Get initial stock
    product_response = client.get(f"/products/{sample_product['id']}")
    initial_stock = product_response.json()["stock"]
    
    # Update the order item (increase quantity)
    update_data = {
        "quantity": 5
    }
    response = client.put(f"/order-items/{order_item_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["quantity"] == 5
    
    # Verify stock was updated
    product_response = client.get(f"/products/{sample_product['id']}")
    assert product_response.json()["stock"] == initial_stock - 3  # 3 more items ordered


def test_delete_order_item(client, sample_order, sample_product):
    """Test deleting an order item."""
    order_item_id = sample_order["order_items"][0]["id"]
    
    # Get initial stock
    product_response = client.get(f"/products/{sample_product['id']}")
    initial_stock = product_response.json()["stock"]
    
    # Delete the order item
    response = client.delete(f"/order-items/{order_item_id}")
    assert response.status_code == 204
    
    # Verify stock was restored
    product_response = client.get(f"/products/{sample_product['id']}")
    assert product_response.json()["stock"] == initial_stock + 2  # 2 items restored
