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
        return f"Square(center=({self.x},{self.y}), side={self.side})"

    def to_dict(self) -> dict:
        return {
            "type": "square",
            "params": {
                "x": self.x,
                "y": self.y,
                "side": self.side
            }
        }

    @classmethod
    def from_dict(cls, data: dict):
        p = data["params"]
        return cls(p["x"], p["y"], p["side"])