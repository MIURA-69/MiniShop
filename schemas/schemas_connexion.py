from pydantic import BaseModel,EmailStr,Field
from typing import  List

class UserSchema (BaseModel):
   
    nombre: str 
    email: EmailStr  
    password: str = Field(..., min_length=6,)

    model_config = {
        "from_attributes": True
    }


 

class ProductSchema (BaseModel):
    
    nombre: str = Field(..., min_length=3,)
    precio: float = Field(..., gt=0, description="El precio debe ser mayor que 0", examples=[0])


    model_config = {
        "from_attributes": True
    }


  



class OrderItemSchema(BaseModel):
    products_id: int = Field(...)
    quantity: int = Field(..., gt=0, description="La cantidad debe ser mayor a 0", examples=[0])

    model_config = {
        "from_attributes": True
    }


class OrderSchemas(BaseModel):
    items: List[OrderItemSchema] = Field(..., description="Lista de productos del pedido")

    model_config = {
        "from_attributes": True
    }




    
    

    