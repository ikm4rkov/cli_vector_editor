from dataclasses import dataclass
from .shape import Shape


@dataclass
class Circle(Shape):

    x: float
    y: float
    r: float

    def __post_init__(self):
        if self.r <= 0:
            raise ValueError("Radius must be positive")

    def info(self) -> str:
        return f"Circle(center=({self.x},{self.y}), r={self.r})"

    def to_dict(self) -> dict:
        return {
            "type": "circle",
            "params": {
                "x": self.x,
                "y": self.y,
                "r": self.r
            }
        }

    @classmethod
    def from_dict(cls, data: dict):
        p = data["params"]
        return cls(p["x"], p["y"], p["r"])