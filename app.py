from fastapi import FastAPI
from category.route import category_router
from product.route import item_router

app = FastAPI()

app.include_router(category_router, prefix="/category", tags=["Category"])
app.include_router(item_router, prefix="/item", tags=["Product"])
