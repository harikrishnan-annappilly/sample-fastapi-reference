from sqlmodel import Field, Relationship
from typing import Optional, List, TYPE_CHECKING
from sqlalchemy.orm import Mapped
from pydantic import BaseModel as BM

from db import get_session
from sqlmodel import select
from base.base import BaseModel

if TYPE_CHECKING:
    from product.models import ItemModel


class CategoryInput(BM):
    name: str = Field(index=True)
    description: Optional[str] = None


class CategoryModel(CategoryInput, BaseModel, table=True):
    # one-to-many: a category has many items
    items: Mapped[List["ItemModel"]] = Relationship(back_populates="category", cascade_delete=True)

    @classmethod
    def unpack(cls, object: CategoryInput):
        return cls.model_validate(object)

    def json_repr(self) -> dict:
        with get_session() as session:
            category = session.get(self.__class__, self.id)
            if not category:
                return self.model_dump()

            return {
                **category.model_dump(),
                "items": [item.model_dump() for item in category.items],
            }
