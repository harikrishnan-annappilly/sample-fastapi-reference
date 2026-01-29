from sqlmodel import Field, Relationship
from typing import Optional, TYPE_CHECKING
from sqlalchemy.orm import Mapped
from pydantic import BaseModel as BM

from db import get_session
from base.base import BaseModel

if TYPE_CHECKING:
    from category.models import CategoryModel


class ItemInput(BM):
    name: str = Field(index=True)
    description: Optional[str] = None
    category_id: Optional[int] = Field(default=None, foreign_key="categorymodel.id", ondelete="CASCADE")


class ItemModel(ItemInput, BaseModel, table=True):
    # allow items without a category (optional FK)
    category: Mapped[Optional["CategoryModel"]] = Relationship(back_populates="items")

    @classmethod
    def unpack(cls, object: ItemInput):
        return cls.model_validate(object)

    def json_repr(self) -> dict:
        # reload the item within a session so relationships can be lazy-loaded safely
        with get_session() as session:
            item = session.get(self.__class__, self.id)
            if not item:
                return self.model_dump()

            return {
                **item.model_dump(),
                "category": item.category.model_dump() if item.category else {},
            }
