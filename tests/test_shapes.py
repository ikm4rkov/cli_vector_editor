import pytest

from shapes.circle import Circle
from shapes.square import Square
from shapes.oval import Oval
from shapes.rectangle import Rectangle


@pytest.mark.parametrize( #через parametrize проверим обработку некорректных параметров создания
    "shape_class, params",
    [
        (Circle, (0, 0, -1)),
        (Square, (0, 0, -5)),
        (Oval, (0, 0, -1, 2)),
        (Oval, (0, 0, 2, -1)),
        (Rectangle, (0, 0, -3, 4)),
        (Rectangle, (0, 0, 4, -3)),
    ]
)
def test_invalid_dimensions(shape_class, params):

    with pytest.raises(ValueError):
        shape_class(*params)