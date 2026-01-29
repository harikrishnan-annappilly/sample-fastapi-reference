from fastapi import APIRouter, HTTPException, Depends
from category.models import CategoryInput, CategoryModel
from typing import Annotated

category_router = APIRouter()


@category_router.get("/all")
def get_categories():
    return [category.json_repr() for category in CategoryModel.get_all()]


@category_router.post("/all")
def post_categories(category: Annotated[CategoryModel, Depends(CategoryModel.unpack)]):
    category.save()
    return category


@category_router.get("/one/{id}", response_model=CategoryModel, responses={404: {"model": CategoryModel}})
def get_single_category(category: Annotated[CategoryModel, Depends(CategoryModel.get_one)]):
    if not category:
        raise HTTPException(status_code=404, detail=f"Not found")
    return category


@category_router.delete("/one/{id}")
def delete_category(id: int):
    category = CategoryModel.get_one(id=id)
    if not category:
        raise HTTPException(status_code=404, detail=f"Not found with id {id}")
    category.delete()
    return {"status": "deleted"}


@category_router.get("/none")
def none_finder():
    category = CategoryModel.get_one(description=None)
    return category
