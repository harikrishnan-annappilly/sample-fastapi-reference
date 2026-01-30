from pydantic import BaseModel as BM
from sqlmodel import Field
from base.base import BaseModel
from .utils import PasswordUtil


class UserInput(BM):
    username: str
    password: str


class UserModel(UserInput, BaseModel, table=True):

    @classmethod
    def unpack(cls, object: UserInput):
        object.password = PasswordUtil.hash_password(object.password)
        return UserModel.model_validate(object)

    def verify_login(self):
        user = self.get_one(username=self.username)
        if not user:
            return False
        return PasswordUtil.verify_password(self.password, user.password)
