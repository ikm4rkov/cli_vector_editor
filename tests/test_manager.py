import pytest

from scene.manager import ShapeManager
from shapes.point import Point

# в названиях функций содержатся указания на проверку чего созданы
def test_add_shape():

    manager = ShapeManager()

    manager.add(Point(1, 2))

    assert len(manager.shapes) == 1


def test_delete_shape():

    manager = ShapeManager()

    manager.add(Point(1, 2))

    manager.delete(0)

    assert len(manager.shapes) == 0


def test_delete_nonexistent():

    manager = ShapeManager()

    with pytest.raises(IndexError):
        manager.delete(5)


def test_list_output():

    manager = ShapeManager()

    manager.add(Point(1, 2))

    output = manager.list()

    assert "Point" in output[0]