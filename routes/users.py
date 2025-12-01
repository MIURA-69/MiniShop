from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database.config import SessionLocal
from models.connection import User
from schemas.schemas_connexion import UserSchema
import bcrypt



router = APIRouter(
    prefix='/user',
    tags=['users']
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@router.get('/', status_code=status.HTTP_200_OK)
def get_all_user(db: Session = Depends(get_db)):
    users = db.query(User).all()

    resultado = []
    for user in users:
        resultado.append({
            "id": user.user_id,
            "nombre": user.nombre,
            "email": user.email
        })

    return resultado



@router.post('/', status_code=status.HTTP_201_CREATED)
def create_user(user_data: UserSchema, db: Session = Depends(get_db)):
    
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail='El email ya está registrado')
    
    
    hashed_password = bcrypt.hashpw(
        user_data.password.encode('utf-8'),
        bcrypt.gensalt()
    ).decode('utf-8')

    # Crear objeto ORM
    new_user = User(
        nombre=user_data.nombre,
        email=user_data.email,
        password=hashed_password
    )

    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "Usuario creado correctamente"}

    
    
   
        
    












