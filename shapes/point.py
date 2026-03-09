from dataclasses import dataclass
from .shape import Shape


@dataclass
class Point(Shape):
    x: float
    y: float

    def info(self) -> str:
        return f"Point({self.x}, {self.y})"