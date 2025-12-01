from sqlalchemy import Column, Integer, String,Float, ForeignKey
from sqlalchemy.orm import relationship

from database.config import Base

class User(Base):
    __tablename__ = "usuarios"

    user_id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    email = Column(String(100), unique=True)
    password = Column(String(100))

    pedidos = relationship("Pedido", back_populates="usuario")



class Product(Base):
    __tablename__ = "productos"

    products_id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), unique=True, nullable=False)
    precio = Column(Float, nullable=False)

    
    items = relationship("OrderItem", back_populates="producto")



class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("usuarios.user_id"))

    usuario = relationship("User", back_populates="pedidos")
    items = relationship("OrderItem", back_populates="pedido")


class OrderItem(Base):
    __tablename__ = "pedidos_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("pedidos.id"))
    products_id = Column(Integer, ForeignKey("productos.products_id"))
    quantity = Column(Integer)

    
    pedido = relationship("Pedido", back_populates="items")
    producto = relationship("Product", back_populates="items")
    
    






























# class UserConnection():
   
    

#     def __init__(self):
#         self.conn = None
#         try: 
#             self.conn = psycopg.connect(
#                  dbname='minishop', \
#                  user='postgres', \
#                  password='12345678', \
#                  host='localhost', \
#                  port='5432'
#             )
#             print('Conexion exitosa a la base de datos')
#         except psycopg.OperationalError as err:
#             print('error al conectar a la base de datos',err)
#             self.conn = None



#     def read_all(self):
#         with self.conn.cursor() as cur:
#             cur.execute("""
#                 SELECT * FROM usuarios
#              """)
#             data = cur.fetchall()
#         return data


#     def write(self, data):
#         errores = []
#         try:
#             with self.conn.cursor() as cur:
#                 cur.execute("""SELECT user_id FROM usuarios WHERE email = %s""", (data["email"],))
#                 if cur.fetchone():
#                     errores.append("Error: el email ya está registrado.")

                


        
#             if errores:
#                 raise HTTPException(status_code=400, detail=errores)


            
#             hashed_password = bcrypt.hashpw(data["password"].encode('utf-8'), bcrypt.gensalt())
#             data["password"] = hashed_password.decode('utf-8')

            

    
#             with self.conn.cursor() as cur:
#                 cur.execute("""
#                     INSERT INTO usuarios (nombre, email, password)
#                     VALUES (%(nombre)s, %(email)s, %(password)s)
#                 """, data)
#             self.conn.commit()
#             print("Usuario creado correctamente")

#         except HTTPException as e:
#             raise e
#         except Exception as e:
#             raise HTTPException(status_code=500, detail=f"Error en el servidor: {e}")


     

        
        



    

        

  

    