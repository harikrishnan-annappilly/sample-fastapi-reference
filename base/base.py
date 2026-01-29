from typing import Optional, Sequence, Type, TypeVar, Any
from sqlmodel import SQLModel, Field, select
from db import get_session
from sqlalchemy.exc import InvalidRequestError

T = TypeVar("T", bound="BaseModel")


class BaseModel(SQLModel):
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Auto-generated; omit from create/update payloads",
    )

    def save(self) -> None:
        """
        Add or update the instance in the DB and refresh this same object in-place.
        """
        with get_session() as session:
            session.add(self)
            session.commit()
            session.refresh(self)

    def delete(self) -> bool:
        """
        Delete the instance by id. Returns True if deleted, False otherwise.
        """
        if self.id is None:
            return False
        with get_session() as session:
            obj = session.get(self.__class__, self.id)
            if obj is None:
                return False
            try:
                session.delete(obj)
                session.commit()
                return True
            except Exception:
                session.rollback()
                raise

    @classmethod
    def get_all(cls: Type[T]) -> Sequence[T]:
        with get_session() as session:
            return session.exec(select(cls)).all()

    @classmethod
    def get_one(cls: Type[T], **kwargs) -> Optional[T]:
        """
        Find a single record matching all provided keyword filters.
        Example: MyModel.get_one(username="alice", active=True)
        """
        with get_session() as session:
            stmt = select(cls)
            conditions = []
            for key, value in kwargs.items():
                if not hasattr(cls, key):
                    raise AttributeError(f"{cls.__name__} has no attribute '{key}'")
                col = getattr(cls, key)
                # use IS NULL for None, equality otherwise
                # This wont get detected in the type checking
                # conditions.append(col.is_(None) if value is None else (col == value))
                conditions.append(col == value)
            stmt = stmt.where(*conditions)
            return session.exec(stmt).first()

    @classmethod
    def unpack(cls, object: Any):
        raise NotImplementedError(f"{cls.__name__}.unpack() must be implemented in subclasses")
