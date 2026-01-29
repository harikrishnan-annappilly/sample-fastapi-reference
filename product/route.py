from fastapi import APIRouter, HTTPException, Depends
from product.models import ItemModel
from category.models import CategoryModel
from typing import Annotated

item_router = APIRouter()


@item_router.get("/all")
def get_items():
    return [item.json_repr() for item in ItemModel.get_all()]


@item_router.post("/all")
def create_item(item: Annotated[ItemModel, Depends(ItemModel.unpack)]):
    category = CategoryModel.get_one(id=item.category_id)
    if not category:
        raise HTTPException(status_code=404, detail="category not found")
    item.save()
    return item


@item_router.get("/one/{id}")
def get_item(id: int):
    item = ItemModel.get_one(id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@item_router.delete("/one/{id}")
def delete_item(id: int):
    item = ItemModel.get_one(id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    item.delete()
    return {"message": "Item deleted successfully"}
