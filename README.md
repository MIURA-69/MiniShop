# MiniShop API

API REST para la gestión de productos, usuarios y pedidos.  
Desarrollada con **FastAPI**, **PostgreSQL**, y **SqlAlchemy**  
siguiendo buenas prácticas de arquitectura y validación con **Pydantic**.

---

##  Descripción

Este proyecto tiene como objetivo ofrecer un sistema básico de gestión para una tienda virtual:  
permite registrar usuarios, crear productos y generar pedidos con sus respectivos detalles.  
Incluye validaciones, manejo de errores con `HTTPException` y autenticación mediante JWT.

---

## Tecnologías principales

- **Python 3.10+**
- **FastAPI**
- **PostgreSQL**
- **SqlAlchemy**
- **Pydantic**
- **Uvicorn**
- **bcrypt**

---

## Instalación y configuración

### 1. Crear entorno virtual

- **python -m venv minishop**

### Activar entorno:
- **minishop\Scripts\activate**       (Windows)
- **source minishop/bin/activate**   (Linux/Mac)



### 2. Instalar dependencias

- **pip install -r requirements.txt**



### 3. Ejecutar el servidor

- **uvicorn main:app --reload**

La API estará disponible en:
- **http://127.0.0.1:8000/docs**

---

## Endpoints principales 

| Método   | Ruta               | Descripción               |
| -------- | -----------------  | ------------------------- |
| `GET`    | `/user`            | Lista todos los usuarios  |
| `POST`   | `/user     `       | Crea un nuevo usuario     |
| `GET`    | `/products`        | Lista todos los productos |
| `POST`   | `/products`        | Crea un nuevo producto    |
| `GET `   | `/orders/report`   | Reporte de ventas         |
| `POST`   | `/orders`          | Crea un nuevo pedido      |
| `GET`    | `/orders{order_id}`| Selecciona un pedido      |

---

## Documentacion automatica

- **Swagger: http://127.0.0.1:8000/docs**

---

## Autor 

- **Jerson Montalvo**

- **Montalvojerson150@gmail.com**












