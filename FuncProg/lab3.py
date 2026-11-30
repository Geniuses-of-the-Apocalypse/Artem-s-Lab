# Lab 2+3) 9b5a5dd410d6fcdabd93ff0b48e007fec906482e4b3ca44c5622d482254caa55

from dataclasses import dataclass
from enum import Enum
from typing import Generic, TypeVar

class LoadState(Enum):
    LOADING = "loading"
    SUCCESS = "success"
    ERROR = "error"

@dataclass(frozen=True)
class User:
    name: str
    age: int
    email: str

T = TypeVar("T")
E = TypeVar("E")

@dataclass(frozen=True)
class Success(Generic[T]):
    value: T

@dataclass(frozen=True)
class Failure(Generic[E]):
    error: E

Result = Success[T] | Failure[E]

def load_users() -> Result[list[User], str]:
    users = [
        User("Чел1", 19, "one@mail.ru"),
        User("Чел2", 12, "two@mail.ru"),
        User("Чел3", 15, "three@mail.ru"),
        User("Чел4", 16, "four@mail.ru")
    ]
    if not users:
        return Failure("Список пуст")
    return Success(users)

result = load_users()

match result:
    case Success(value):
        print("Пользователи:", value)
    case Failure(error):
        print("Ошибка:", error)
