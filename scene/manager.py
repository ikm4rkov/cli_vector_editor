'''Менеджер списка фигур.'''


from typing import List
from shapes.shape import Shape


class ShapeManager:

    def __init__(self) -> None:
        self.shapes: List[Shape] = []

    def add(self, shape: Shape) -> None:
        self.shapes.append(shape)

    def delete(self, index: int) -> None:

        if index < 0 or index >= len(self.shapes):
            raise IndexError("Shape does not exist")

        del self.shapes[index]

    def list(self) -> List[str]:
        return [f"{i}: {s.info()}" for i, s in enumerate(self.shapes)]