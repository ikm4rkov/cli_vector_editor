from dataclasses import dataclass
from .shape import Shape


@dataclass
class Oval(Shape):

    x: float
    y: float
    rx: float
    ry: float

    def __post_init__(self):
        if self.rx <= 0 or self.ry <= 0:
            raise ValueError("Both radii must be positive")

    def info(self) -> str:
        return f"Oval(center=({self.x},{self.y}), rx={self.rx}, ry={self.ry})"

    def to_dict(self) -> dict:
        return {
            "type": "oval",
            "params": {
                "x": self.x,
                "y": self.y,
                "rx": self.rx,
                "ry": self.ry
            }
        }

    @classmethod
    def from_dict(cls, data: dict):
        p = data["params"]
        return cls(p["x"], p["y"], p["rx"], p["ry"])