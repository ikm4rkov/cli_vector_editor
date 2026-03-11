'''Менеджер списка фигур'''
import json
from pathlib import Path

from shapes.point import Point
from shapes.segment import Segment
from shapes.circle import Circle
from shapes.square import Square
from shapes.oval import Oval
from shapes.rectangle import Rectangle


SHAPE_CLASSES = {
    "point": Point,
    "segment": Segment,
    "circle": Circle,
    "square": Square,
    "oval": Oval,
    "rectangle": Rectangle,
}


class ShapeManager:

    def __init__(self):

        self.shapes = []

    def add(self, shape):

        self.shapes.append(shape)

    def delete(self, idx: int):

        del self.shapes[idx]

    def list(self):

        return [
            f"{i}: {shape.info()}"
            for i, shape in enumerate(self.shapes)
        ]

    def export_list(self, path: Path):

        data = {
            "shapes": [s.to_dict() for s in self.shapes]
        }

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def import_list(self, path: Path):

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)

        except json.JSONDecodeError:
            raise ValueError("Incorrect JSON file")

        self.shapes.clear()

        for item in data["shapes"]:

            shape_type = item["type"]

            if shape_type not in SHAPE_CLASSES:
                raise ValueError(f"Unknown shape type: {shape_type}")

            cls = SHAPE_CLASSES[shape_type]

            shape = cls.from_dict(item)

            self.shapes.append(shape)