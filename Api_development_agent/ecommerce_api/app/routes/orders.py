"""Order routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from app.database import get_db
from app.models.order import Order, OrderStatus
from app.models.order_item import OrderItem
from app.models.product import Product
from app.schemas.order import OrderCreate, OrderUpdate, OrderResponse

router = APIRouter(prefix="/orders", tags=["orders"])


@router.get("/", response_model=List[OrderResponse], status_code=status.HTTP_200_OK)
async def list_orders(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
) -> List[OrderResponse]:
    """
    List all orders.
    
    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of orders
    """
    orders = db.query(Order).offset(skip).limit(limit).all()
    return orders


@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
async def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
) -> OrderResponse:
    """
    Create a new order with order items.
    
    Args:
        order: Order data with order items
        db: Database session
        
    Returns:
        Created order
        
    Raises:
        HTTPException: If order creation fails
    """
    try:
        order_date = order.order_date if order.order_date else date.today()
        total_amount = 0.0
        
        # Create order
        db_order = Order(
            order_date=order_date,
            total_amount=0.0,
            status=OrderStatus.PENDING
        )
        db.add(db_order)
        db.flush()  # Get the order ID
        
        # Process order items
        for item_data in order.order_items:
            product_id = item_data.get("product_id")
            quantity = item_data.get("quantity")
            
            if not product_id or not quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Each order item must have product_id and quantity"
                )
            
            # Get product
            product = db.query(Product).filter(Product.id == product_id).first()
            if not product:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product with ID {product_id} not found"
                )
            
            # Check stock availability
            if product.stock < quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock for product {product.name}. Available: {product.stock}, Requested: {quantity}"
                )
            
            # Calculate item total
            item_price = product.price
            item_total = item_price * quantity
            total_amount += item_total
            
            # Create order item
            db_order_item = OrderItem(
                order_id=db_order.id,
                product_id=product_id,
                quantity=quantity,
                price=item_price
            )
            db.add(db_order_item)
            
            # Update product stock
            product.stock -= quantity
        
        # Update order total
        db_order.total_amount = total_amount
        
        db.commit()
        db.refresh(db_order)
        return db_order
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create order: {str(e)}"
        )


@router.get("/{order_id}", response_model=OrderResponse, status_code=status.HTTP_200_OK)
async def get_order(
    order_id: int,
    db: Session = Depends(get_db)
) -> OrderResponse:
    """
    Get a specific order by ID.
    
    Args:
        order_id: Order ID
        db: Database session
        
    Returns:
        Order details
        
    Raises:
        HTTPException: If order not found
    """
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order with ID {order_id} not found"
        )
    return order


@router.put("/{order_id}", response_model=OrderResponse, status_code=status.HTTP_200_OK)
async def update_order(
    order_id: int,
    order_update: OrderUpdate,
    db: Session = Depends(get_db)
) -> OrderResponse:
    """
    Update an order.
    
    Args:
        order_id: Order ID
        order_update: Updated order data
        db: Database session
        
    Returns:
        Updated order
        
    Raises:
        HTTPException: If order not found or update fails
    """
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if not db_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order with ID {order_id} not found"
        )
    
    try:
        update_data = order_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_order, field, value)
        
        db.commit()
        db.refresh(db_order)
        return db_order
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update order: {str(e)}"
        )


@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order(
    order_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Delete an order.
    
    Args:
        order_id: Order ID
        db: Database session
        
    Raises:
        HTTPException: If order not found or deletion fails
    """
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if not db_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order with ID {order_id} not found"
        )
    
    try:
        # Restore product stock when deleting order
        for order_item in db_order.order_items:
            product = db.query(Product).filter(Product.id == order_item.product_id).first()
            if product:
                product.stock += order_item.quantity
        
        db.delete(db_order)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to delete order: {str(e)}"
        )
