from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.auth import verify_token
from database.config import SessionLocal
from models.connection import User,Product,Pedido,OrderItem
from schemas.schemas_connexion import OrderSchemas, OrderItemSchema

router = APIRouter(
    prefix="/Orders",
    tags=['Orders']
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()





@router.post("/orders")
def create_order(
    order: OrderSchemas,
    user_id: int = Depends(verify_token),   
    db: Session = Depends(get_db)
):

    #Verificar usuario exista
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"El usuario con id {user_id} no existe.")

    #Crear pedido 
    nuevo_pedido = Pedido(user_id=user_id)
    db.add(nuevo_pedido)
    db.commit()
    db.refresh(nuevo_pedido)

    # insertar los items
    for item in order.items:

        # Verificar que producto exista
        producto = db.query(Product).filter(Product.products_id == item.products_id).first()
        if not producto:
            raise HTTPException(
                status_code=404,
                detail=f"El producto con id {item.products_id} no existe."
            )

        # Crear item del pedido
        nuevo_item = OrderItem(
            order_id=nuevo_pedido.id,
            products_id=item.products_id,
            quantity=item.quantity
        )
        db.add(nuevo_item)

    
    db.commit()
    db.refresh(nuevo_pedido)

    return {
        "message": "Pedido creado correctamente",
        "order_id": nuevo_pedido.id,
        "items": order.items
    }



@router.get("/order/{order_id}")
def get_order(
    order_id: int,user_id: int = Depends(verify_token),db: Session = Depends(get_db)
):

    
    pedido = db.query(Pedido).filter(Pedido.id == order_id).first()
    if not pedido:
        raise HTTPException(status_code=404, detail=f"El pedido {order_id} no existe.")

    #Obtener items
    items = db.query(OrderItem).filter(OrderItem.order_id == order_id).all()

    productos = []
    total = 0

    for item in items:
        subtotal = item.quantity * item.producto.precio
        total += subtotal

        productos.append({
            "nombre": item.producto.nombre,
            "subtotal": subtotal
        })

    return {
        "order_id": order_id,
        "productos": productos,
        "total": total
    }



@router.get("/Orders/Report")
def sales_report(
    user_id: int = Depends(verify_token),  
    db: Session = Depends(get_db)
):

    total_orders = db.query(Pedido).count()

    total_revenue_raw = (
        db.query(Product.precio * OrderItem.quantity)
        .join(OrderItem.producto)
        .all()
    )
    total_revenue = sum(x[0] for x in total_revenue_raw)

    top_products = (
        db.query(Product.nombre, OrderItem.quantity)
        .join(OrderItem.producto)
        .all()
    )

    top_products_list = [
        {"name": t[0], "units_sold": t[1]} for t in top_products
    ]

    return {
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "top_products": top_products_list
    }


