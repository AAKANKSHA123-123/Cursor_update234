# Product Catalog API

A RESTful API for managing product catalog built with FastAPI, SQLAlchemy, and Pydantic.

## Features

- ✅ Full CRUD operations for products
- ✅ Request validation using Pydantic
- ✅ Automatic API documentation (OpenAPI/Swagger)
- ✅ SQLite database (easily configurable for PostgreSQL/MySQL)
- ✅ Comprehensive unit tests
- ✅ Error handling

## API Endpoints

- `GET /products` - List all products
- `POST /products` - Create a new product
- `GET /products/{id}` - Get a specific product
- `PUT /products/{id}` - Update a product
- `DELETE /products/{id}` - Delete a product

## Product Fields

- `name` (required): Product name (1-100 characters)
- `description` (optional): Product description (max 500 characters)
- `price` (required): Product price (must be greater than 0)
- `stock_quantity` (optional): Stock quantity (default: 0)
- `category` (optional): Product category (max 50 characters)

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
    "description": "High-performance laptop",
    "price": 999.99,
    "stock_quantity": 50,
    "category": "Electronics"
  }'
```

### List All Products
```bash
curl "http://localhost:8000/products/"
```

### Get a Product
```bash
curl "http://localhost:8000/products/1"
```

### Update a Product
```bash
curl -X PUT "http://localhost:8000/products/1" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Laptop",
    "price": 1099.99
  }'
```

### Delete a Product
```bash
curl -X DELETE "http://localhost:8000/products/1"
```

## Project Structure

```
product_catalog_api/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── database.py          # Database configuration
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   └── product.py
│   ├── routes/               # API routes
│   │   ├── __init__.py
│   │   └── products.py
│   └── schemas/              # Pydantic schemas
│       ├── __init__.py
│       └── product.py
├── tests/                     # Unit tests
│   ├── __init__.py
│   └── test_products.py
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Environment Variables

You can configure the database URL using environment variables:

```bash
export DATABASE_URL="sqlite:///./product_catalog.db"
```

For PostgreSQL:
```bash
export DATABASE_URL="postgresql://user:password@localhost/dbname"
```

## License

MIT
