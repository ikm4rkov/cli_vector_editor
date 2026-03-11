from dataclasses import dataclass
from .shape import Shape


@dataclass
class Point(Shape):

    x: float
    y: float

    def info(self) -> str:
        return f"Point({self.x}, {self.y})"

    def to_dict(self) -> dict:
        return {
            "type": "point",
            "params": {
                "x": self.x,
                "y": self.y
            }
        }

    @classmethod
    def from_dict(cls, data: dict):
        p = data["params"]
        return cls(p["x"], p["y"])