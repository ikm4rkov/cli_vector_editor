from dataclasses import dataclass
from .shape import Shape


@dataclass
class Segment(Shape):

    x1: float
    y1: float
    x2: float
    y2: float

    def info(self) -> str:
        return f"Segment(({self.x1},{self.y1}) -> ({self.x2},{self.y2}))"

    def to_dict(self) -> dict:
        return {
            "type": "segment",
            "params": {
                "x1": self.x1,
                "y1": self.y1,
                "x2": self.x2,
                "y2": self.y2
            }
        }

    @classmethod
    def from_dict(cls, data: dict):
        p = data["params"]
        return cls(p["x1"], p["y1"], p["x2"], p["y2"])