# Library Management API

A RESTful API for managing library books, members, and borrowing records built with FastAPI, SQLAlchemy, and Pydantic.

## Features

- ✅ Full CRUD operations for books and members
- ✅ Borrow and return book functionality
- ✅ Request validation using Pydantic
- ✅ Automatic API documentation (OpenAPI/Swagger)
- ✅ SQLite database (easily configurable for PostgreSQL/MySQL)
- ✅ Comprehensive unit tests
- ✅ Error handling
- ✅ SQLAlchemy relationships between entities

## API Endpoints

### Books
- `GET /books` - List all books
- `POST /books` - Create a new book
- `GET /books/{id}` - Get a specific book
- `PUT /books/{id}` - Update a book
- `DELETE /books/{id}` - Delete a book

### Members
- `GET /members` - List all members
- `POST /members` - Create a new member
- `GET /members/{id}` - Get a specific member
- `PUT /members/{id}` - Update a member
- `DELETE /members/{id}` - Delete a member

### Borrowing
- `POST /borrowing/borrow` - Borrow a book
- `PUT /borrowing/return/{id}` - Return a book
- `GET /borrowing/member/{member_id}/books` - Get all books borrowed by a member
- `GET /borrowing/book/{book_id}/members` - Get all members who borrowed a specific book
- `GET /borrowing` - List all borrowing records

### Utility
- `GET /health` - Health check endpoint

## Data Models

### Book Fields
- `title` (required): Book title (1-200 characters)
- `author` (required): Book author (1-100 characters)
- `isbn` (required): ISBN number (10-20 characters, unique)
- `published_date` (optional): Publication date
- `available_copies` (optional): Number of available copies (default: 0)

### Member Fields
- `name` (required): Member name (1-100 characters)
- `email` (required): Member email address (unique)
- `membership_date` (required): Membership start date

### Borrowing Record Fields
- `book_id` (required): Book ID
- `member_id` (required): Member ID
- `borrow_date` (required): Borrow date
- `return_date` (optional): Return date
- `status` (required): Borrowing status (`borrowed` or `returned`)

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

### Create a Book
```bash
curl -X POST "http://localhost:8000/books/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "isbn": "978-0-7432-7356-5",
    "published_date": "1925-04-10",
    "available_copies": 5
  }'
```

### Create a Member
```bash
curl -X POST "http://localhost:8000/members/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "membership_date": "2024-01-15"
  }'
```

### Borrow a Book
```bash
curl -X POST "http://localhost:8000/borrowing/borrow" \
  -H "Content-Type: application/json" \
  -d '{
    "book_id": 1,
    "member_id": 1
  }'
```

### Return a Book
```bash
curl -X PUT "http://localhost:8000/borrowing/return/1"
```

### Get Books Borrowed by a Member
```bash
curl "http://localhost:8000/borrowing/member/1/books"
```

### Get Members Who Borrowed a Book
```bash
curl "http://localhost:8000/borrowing/book/1/members"
```

## Project Structure

```
library_management_api/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── database.py          # Database configuration
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── book.py
│   │   ├── member.py
│   │   └── borrowing.py
│   ├── routes/               # API routes
│   │   ├── __init__.py
│   │   ├── books.py
│   │   ├── members.py
│   │   └── borrowing.py
│   └── schemas/              # Pydantic schemas
│       ├── __init__.py
│       ├── book.py
│       ├── member.py
│       └── borrowing.py
├── tests/                     # Unit tests
│   ├── __init__.py
│   ├── test_books.py
│   ├── test_members.py
│   └── test_borrowing.py
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Environment Variables

You can configure the database URL using environment variables:

```bash
export DATABASE_URL="sqlite:///./library_management.db"
```

For PostgreSQL:
```bash
export DATABASE_URL="postgresql://user:password@localhost/dbname"
```

## License

MIT
