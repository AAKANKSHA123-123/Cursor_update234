"""Main FastAPI application."""

from fastapi import FastAPI
from app.database import engine, Base
from app.routes import products, orders, order_items

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="E-commerce API",
    description="A RESTful API for managing e-commerce products, orders, and order items",
    version="1.0.0"
)

# Include routers
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(order_items.router)


@app.get("/")
async def root():
    """
    Root endpoint.
    
    Returns:
        Welcome message
    """
    return {
        "message": "Welcome to E-commerce API",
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
