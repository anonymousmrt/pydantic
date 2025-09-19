from typing import TypeVar, Any
from pydantic import BaseModel, ConfigDict, create_model, PrivateAttr
from datetime import datetime
from random import randint
import inspect

TypeT = TypeVar('TypeT')

Children = create_model('Children', name=str, age=(int, 5))

class User[TypeT](BaseModel):
    name: str
    age: int
    details: TypeT
    children: list[Children]

class Group[TypeT](BaseModel):
    a: int
    b: float
    c: str | None = None
    users: list[User[TypeT]]

    model_config = ConfigDict(extra='allow')


# print(Group[int](a=3, b='2.72', c=None, users=[{'name': 'John Doe', 'age': 30, 'details': 1, 'children': [{'name': 'John Junior Doe', 'age': 3}]}]).model_dump())

class TimeAwareModel(BaseModel):
    _created_at: datetime = PrivateAttr(default_factory=datetime.now)
    _secret_value: str
    id : int

    def model_post_init(self, context: Any) -> None:
        self._secret_value = randint(1, 100)

m = TimeAwareModel(id=1)
print(m._created_at)
print(m._secret_value)

print(inspect.signature(TimeAwareModel))