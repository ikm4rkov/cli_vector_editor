from dataclasses import dataclass
from .shape import Shape


@dataclass # здесь и далее упростим создание базовых "магических" методов с помощью dataclass
class Circle(Shape):

    x: float
    y: float
    r: float

    def __post_init__(self):
        if self.r <= 0:
            raise ValueError("Radius must be positive")

    def info(self) -> str:
        return f"Circle(center=({self.x},{self.y}), r={self.r})"