from sqlalchemy.orm import Session
from models import Product, Order
from schemas import ProductCreate, OrderCreate
from fastapi import HTTPException

def calculate_total_price(price: float, quantity: int) -> float:
    if quantity <= 0:
        raise ValueError("Ilość musi być większa niż 0")
    return price * quantity

def create_product(db: Session, product: ProductCreate):
    db_product = Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def place_order(db: Session, order: OrderCreate, user_id: int):
    product = db.query(Product).filter(Product.id == order.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Produkt nie znaleziony")
    
    total = calculate_total_price(product.price, order.quantity)
    
    db_order = Order(user_id=user_id, product_id=order.product_id, quantity=order.quantity)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order