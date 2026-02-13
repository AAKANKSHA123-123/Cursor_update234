"""Order Item routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.order_item import OrderItem
from app.models.order import Order
from app.models.product import Product
from app.schemas.order_item import OrderItemCreate, OrderItemUpdate, OrderItemResponse

router = APIRouter(prefix="/order-items", tags=["order-items"])


@router.get("/", response_model=List[OrderItemResponse], status_code=status.HTTP_200_OK)
async def list_order_items(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
) -> List[OrderItemResponse]:
    """
    List all order items.
    
    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of order items
    """
    order_items = db.query(OrderItem).offset(skip).limit(limit).all()
    return order_items


@router.get("/order/{order_id}", response_model=List[OrderItemResponse], status_code=status.HTTP_200_OK)
async def get_order_items_by_order(
    order_id: int,
    db: Session = Depends(get_db)
) -> List[OrderItemResponse]:
    """
    Get all order items for a specific order.
    
    Args:
        order_id: Order ID
        db: Database session
        
    Returns:
        List of order items
        
    Raises:
        HTTPException: If order not found
    """
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order with ID {order_id} not found"
        )
    
    order_items = db.query(OrderItem).filter(OrderItem.order_id == order_id).all()
    return order_items


@router.get("/{order_item_id}", response_model=OrderItemResponse, status_code=status.HTTP_200_OK)
async def get_order_item(
    order_item_id: int,
    db: Session = Depends(get_db)
) -> OrderItemResponse:
    """
    Get a specific order item by ID.
    
    Args:
        order_item_id: Order Item ID
        db: Database session
        
    Returns:
        Order item details
        
    Raises:
        HTTPException: If order item not found
    """
    order_item = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    if not order_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order item with ID {order_item_id} not found"
        )
    return order_item


@router.put("/{order_item_id}", response_model=OrderItemResponse, status_code=status.HTTP_200_OK)
async def update_order_item(
    order_item_id: int,
    order_item_update: OrderItemUpdate,
    db: Session = Depends(get_db)
) -> OrderItemResponse:
    """
    Update an order item.
    
    Args:
        order_item_id: Order Item ID
        order_item_update: Updated order item data
        db: Database session
        
    Returns:
        Updated order item
        
    Raises:
        HTTPException: If order item not found or update fails
    """
    db_order_item = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    if not db_order_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order item with ID {order_item_id} not found"
        )
    
    try:
        # If quantity is being updated, check stock and update order total
        if order_item_update.quantity is not None:
            product = db.query(Product).filter(Product.id == db_order_item.product_id).first()
            order = db.query(Order).filter(Order.id == db_order_item.order_id).first()
            
            if not product or not order:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Product or Order not found"
                )
            
            quantity_diff = order_item_update.quantity - db_order_item.quantity
            
            # Check stock availability
            if quantity_diff > 0 and product.stock < quantity_diff:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock. Available: {product.stock}, Requested: {quantity_diff}"
                )
            
            # Update stock
            product.stock -= quantity_diff
            
            # Update order total
            old_item_total = db_order_item.quantity * db_order_item.price
            new_item_total = order_item_update.quantity * db_order_item.price
            order.total_amount += (new_item_total - old_item_total)
        
        update_data = order_item_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_order_item, field, value)
        
        db.commit()
        db.refresh(db_order_item)
        return db_order_item
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update order item: {str(e)}"
        )


@router.delete("/{order_item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order_item(
    order_item_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Delete an order item.
    
    Args:
        order_item_id: Order Item ID
        db: Database session
        
    Raises:
        HTTPException: If order item not found or deletion fails
    """
    db_order_item = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    if not db_order_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order item with ID {order_item_id} not found"
        )
    
    try:
        # Restore product stock and update order total
        product = db.query(Product).filter(Product.id == db_order_item.product_id).first()
        order = db.query(Order).filter(Order.id == db_order_item.order_id).first()
        
        if product:
            product.stock += db_order_item.quantity
        
        if order:
            item_total = db_order_item.quantity * db_order_item.price
            order.total_amount -= item_total
        
        db.delete(db_order_item)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to delete order item: {str(e)}"
        )
