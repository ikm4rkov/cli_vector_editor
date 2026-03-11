from dataclasses import dataclass
from .shape import Shape


@dataclass
class Rectangle(Shape):

    x: float
    y: float
    width: float
    height: float

    def __post_init__(self):
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Width and height must be positive")

    def info(self) -> str:
        return f"Rectangle(center=({self.x},{self.y}), width={self.width}, height={self.height})"

    def to_dict(self) -> dict:
        return {
            "type": "rectangle",
            "params": {
                "x": self.x,
                "y": self.y,
                "width": self.width,
                "height": self.height
            }
        }

    @classmethod
    def from_dict(cls, data: dict):
        p = data["params"]
        return cls(p["x"], p["y"], p["width"], p["height"])