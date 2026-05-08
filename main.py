from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
import models, schemas, auth, services
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="E-commerce API")

@app.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Użytkownik już istnieje")
    hashed_pw = auth.get_password_hash(user.password)
    new_user = models.User(username=user.username, hashed_password=hashed_pw)
    db.add(new_user)
    db.commit()
    return {"message": "Zarejestrowano pomyślnie"}

@app.get("/login")
def login(current_user: models.User = Depends(auth.get_current_user)):
    return {"message": f"Zalogowano jako {current_user.username}"}

@app.get("/products", response_model=list[schemas.ProductOut])
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@app.post("/products", response_model=schemas.ProductOut, status_code=201)
def add_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return services.create_product(db, product)

@app.post("/orders", response_model=schemas.OrderOut, status_code=201)
def create_order(
    order: schemas.OrderCreate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(auth.get_current_user)
):
    return services.place_order(db, order, user_id=current_user.id)