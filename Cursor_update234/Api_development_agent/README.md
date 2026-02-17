# Python API Development Agent

A Cursor-based AI agent for creating REST APIs using Python and FastAPI.

## How to Use

1. The agent is configured via `.cursorrules`
2. Simply describe what API you want to build
3. The agent will generate Python code using FastAPI

## Example Prompts

- "Create a simple user API with Python"
- "Build a todo list API using FastAPI"
- "Make a product CRUD API with Python"
- "Create an e-commerce API with products and orders"

**📋 See `SAMPLE_USE_CASES.md` for 15+ detailed test cases!**

## Tech Stack

- **Python 3.9+**
- **FastAPI** - Modern, fast web framework
- **Pydantic** - Data validation
- **SQLAlchemy** - Database ORM
- **pytest** - Testing framework

## What the Agent Does

- Creates FastAPI endpoints
- Generates CRUD operations
- Adds Pydantic validation models
- Creates pytest unit tests
- Generates automatic OpenAPI/Swagger documentation

## Getting Started

1. Install dependencies:
```bash
pip install fastapi uvicorn pydantic sqlalchemy pytest
```

2. Run your API:
```bash
uvicorn main:app --reload
```

3. View documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

No coding required - just describe what you need!
