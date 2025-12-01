from fastapi import FastAPI
from routes.users import router as users_router
from routes.products import router as products_router
from routes.orders import router as orders_router
from core.login import router as login_router


app=FastAPI()

app.include_router(login_router)
app.include_router(users_router)
app.include_router(products_router)
app.include_router(orders_router)


