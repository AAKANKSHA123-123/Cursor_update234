"""Main FastAPI application."""

from fastapi import FastAPI
from app.database import engine, Base
from app.routes import books, members, borrowing

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Library Management API",
    description="A RESTful API for managing library books, members, and borrowing records",
    version="1.0.0"
)

# Include routers
app.include_router(books.router)
app.include_router(members.router)
app.include_router(borrowing.router)


@app.get("/")
async def root():
    """
    Root endpoint.
    
    Returns:
        Welcome message
    """
    return {
        "message": "Welcome to Library Management API",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        API health status
    """
    return {"status": "healthy"}
