from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def info(self) -> str: # сделаем обязательным метод (get) info для каждого геометрического объекта
        ...

    @abstractmethod
    def to_dict(self) -> dict:
        ...

    @classmethod
    @abstractmethod
    def from_dict(cls, data: dict):
        ...