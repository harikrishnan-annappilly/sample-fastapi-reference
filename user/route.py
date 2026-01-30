from fastapi import APIRouter, HTTPException, Depends
from typing import Annotated
from .model import UserModel, UserInput
from .utils import PasswordUtil

user_router = APIRouter()


@user_router.post("/login")
def login(user: UserInput):
    logged_user = UserModel.get_one(username=user.username)
    if not logged_user:
        raise HTTPException(status_code=404, detail="Username not found")
    if not PasswordUtil.verify_password(user.password, logged_user.password):
        raise HTTPException(status_code=401, detail="Password incorrect")
    return {"status": "Login success"}


@user_router.delete("/delete")
def delete(user: UserInput):
    logged_user = UserModel.get_one(username=user.username)
    if not logged_user:
        raise HTTPException(status_code=404, detail="Username not found")
    if not PasswordUtil.verify_password(user.password, logged_user.password):
        raise HTTPException(status_code=401, detail="Password incorrect")
    logged_user.delete()
    return {"status": "Deleted user"}


@user_router.post("/register")
def register(user: Annotated[UserModel, Depends(UserModel.unpack)]):
    user.save()
    return user
