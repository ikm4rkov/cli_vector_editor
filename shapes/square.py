from dataclasses import dataclass
from .shape import Shape


@dataclass
class Square(Shape):

    x: float
    y: float
    side: float

    def __post_init__(self):
        if self.side <= 0:
            raise ValueError("Side must be positive")

    def info(self) -> str:
        return f"Square(({self.x},{self.y}), side={self.side})"