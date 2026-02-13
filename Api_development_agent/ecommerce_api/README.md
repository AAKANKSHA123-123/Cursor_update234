# E-commerce API

A RESTful API for managing e-commerce products, orders, and order items built with FastAPI, SQLAlchemy, and Pydantic.

## Features

- ✅ Full CRUD operations for products and orders
- ✅ Order items management with proper relationships
- ✅ Automatic stock management (decreases on order, restores on cancellation)
- ✅ Request validation using Pydantic
- ✅ Automatic API documentation (OpenAPI/Swagger)
- ✅ SQLite database (easily configurable for PostgreSQL/MySQL)
- ✅ Comprehensive unit tests
- ✅ Error handling
- ✅ SQLAlchemy relationships between entities

## API Endpoints

### Products
- `GET /products` - List all products
- `POST /products` - Create a new product
- `GET /products/{id}` - Get a specific product
- `PUT /products/{id}` - Update a product
- `DELETE /products/{id}` - Delete a product

### Orders
- `GET /orders` - List all orders
- `POST /orders` - Create a new order (with order items)
- `GET /orders/{id}` - Get a specific order
- `PUT /orders/{id}` - Update an order
- `DELETE /orders/{id}` - Delete an order (restores product stock)

### Order Items
- `GET /order-items` - List all order items
- `GET /order-items/order/{order_id}` - Get all items for a specific order
- `GET /order-items/{id}` - Get a specific order item
- `PUT /order-items/{id}` - Update an order item
- `DELETE /order-items/{id}` - Delete an order item (restores product stock)

### Utility
- `GET /health` - Health check endpoint

## Data Models

### Product Fields
- `name` (required): Product name (1-200 characters)
- `price` (required): Product price (must be greater than 0)
- `description` (optional): Product description (max 500 characters)
- `stock` (optional): Stock quantity (default: 0)

### Order Fields
- `order_date` (required): Order date
- `total_amount` (auto-calculated): Total order amount
- `status` (required): Order status (`pending`, `processing`, `shipped`, `delivered`, `cancelled`)

### Order Item Fields
- `order_id` (required): Order ID
- `product_id` (required): Product ID
- `quantity` (required): Item quantity (must be greater than 0)
- `price` (auto-set): Item price from product

## Installation

1. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

Start the development server:
```bash
uvicorn app.main:app --reload
```

The API will be available at:
- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Running Tests

Run all tests:
```bash
pytest
```

Run tests with verbose output:
```bash
pytest -v
```

## Example Usage

### Create a Product
```bash
curl -X POST "http://localhost:8000/products/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "price": 999.99,
    "description": "High-performance laptop",
    "stock": 50
  }'
```

### Create an Order
```bash
curl -X POST "http://localhost:8000/orders/" \
  -H "Content-Type: application/json" \
  -d '{
    "order_items": [
      {
        "product_id": 1,
        "quantity": 2
      }
    ]
  }'
```

### List All Orders
```bash
curl "http://localhost:8000/orders/"
```

### Get Order Items for an Order
```bash
curl "http://localhost:8000/order-items/order/1"
```

### Update Order Status
```bash
curl -X PUT "http://localhost:8000/orders/1" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "processing"
  }'
```

## Project Structure

```
ecommerce_api/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── database.py          # Database configuration
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── product.py
│   │   ├── order.py
│   │   └── order_item.py
│   ├── routes/               # API routes
│   │   ├── __init__.py
│   │   ├── products.py
│   │   ├── orders.py
│   │   └── order_items.py
│   └── schemas/              # Pydantic schemas
│       ├── __init__.py
│       ├── product.py
│       ├── order.py
│       └── order_item.py
├── tests/                     # Unit tests
│   ├── __init__.py
│   ├── test_products.py
│   ├── test_orders.py
│   └── test_order_items.py
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Environment Variables

You can configure the database URL using environment variables:

```bash
export DATABASE_URL="sqlite:///./ecommerce.db"
```

For PostgreSQL:
```bash
export DATABASE_URL="postgresql://user:password@localhost/dbname"
```

## Key Features

- **Automatic Stock Management**: When an order is created, product stock is automatically decreased. When an order is deleted, stock is restored.
- **Order Total Calculation**: Order total is automatically calculated based on order items.
- **Stock Validation**: Orders cannot be created if there's insufficient stock.
- **Cascade Deletes**: Deleting an order automatically deletes its order items.

## License

MIT
