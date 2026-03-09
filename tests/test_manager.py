import pytest
from scene.manager import ShapeManager
from shapes.point import Point


def test_add_shape(): # просто создание точки

    manager = ShapeManager()

    manager.add(Point(1, 2))

    assert len(manager.shapes) == 1


def test_delete_shape(): # создание еще одной точки и удаление первой

    manager = ShapeManager()

    manager.add(Point(1, 2))
    manager.delete(0)

    assert len(manager.shapes) == 0


def test_delete_nonexistent(): # проверка на удаление несуществующего объекта по id

    manager = ShapeManager()

    with pytest.raises(IndexError):
        manager.delete(5)