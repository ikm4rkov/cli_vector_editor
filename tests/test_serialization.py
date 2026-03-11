import pytest

from scene.manager import ShapeManager

from shapes.point import Point
from shapes.circle import Circle
from shapes.square import Square
from shapes.oval import Oval
from shapes.rectangle import Rectangle


@pytest.mark.parametrize(
    "shape",
    [
        Point(1, 2),
        Circle(0, 0, 5),
        Square(0, 0, 3),
        Oval(0, 0, 4, 2),
        Rectangle(0, 0, 5, 6),
    ]
)
def test_shape_serialization(shape):

    data = shape.to_dict()

    restored = type(shape).from_dict(data)

    assert restored.info() == shape.info()


def test_serialization_roundtrip(tmp_path):

    manager = ShapeManager()

    manager.add(Point(1, 2))
    manager.add(Circle(0, 0, 5))

    path = tmp_path / "scene.json"

    manager.export_list(path)

    manager2 = ShapeManager()

    manager2.import_list(path)

    assert manager2.shapes == manager.shapes # проверим равенство двух списков: одного исходного и второго копию через экспорт и импорт


def test_export_empty_scene(tmp_path):

    manager = ShapeManager()

    path = tmp_path / "scene.json"

    manager.export_list(path)

    assert path.exists()


def test_import_invalid_json(tmp_path):

    file = tmp_path / "bad.json"

    file.write_text("{ invalid json")

    manager = ShapeManager()

    with pytest.raises(ValueError):
        manager.import_list(file)


def test_unknown_shape_type(tmp_path):

    file = tmp_path / "scene.json"

    file.write_text(
        """
        {
          "shapes": [
            {
              "type": "triangle",
              "params": {}
            }
          ]
        }
        """
    )

    manager = ShapeManager()

    with pytest.raises(ValueError):
        manager.import_list(file)