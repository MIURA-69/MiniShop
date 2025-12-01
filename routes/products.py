from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.auth import verify_token
from database.config import SessionLocal
from models.connection import Product
from schemas.schemas_connexion import ProductSchema

router = APIRouter(
    prefix="/products",
    tags=['products']
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", status_code=status.HTTP_200_OK)
def get_all_products(user_id: int = Depends(verify_token), db: Session = Depends(get_db)):
    products = db.query(Product).all()
    return products


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_products(product_data: ProductSchema,user_id: int = Depends(verify_token),db: Session = Depends(get_db),):

    existing_product = db.query(Product).filter(
        Product.nombre == product_data.nombre,
        
    ).first()

    if existing_product:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"El producto '{product_data.nombre}' ya existe."
        )

    
    new_product = Product(
        nombre=product_data.nombre,
        precio=product_data.precio
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return {"message": "Producto creado correctamente"}



   




