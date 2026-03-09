import pytest
from shapes.circle import Circle
from shapes.square import Square


def test_circle_negative_radius(): # проверка на создание круга с недопустимым значением радиуса

    with pytest.raises(ValueError):
        Circle(0, 0, -1)


def test_square_negative_side(): # проврерка на создание квадрата с недопустимым значением радиуса

    with pytest.raises(ValueError):
        Square(0, 0, -5)