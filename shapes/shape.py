from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def info(self) -> str: # сделаем обязательным метод (get) info для каждого геометрического объекта
        ...