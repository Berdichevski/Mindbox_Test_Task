import math
import pytest
from shapes import Circle, Triangle, area_of

def test_circle_area():
    c = Circle(1)
    assert math.isclose(area_of(c), math.pi)

def test_triangle_area():
    t = Triangle(3, 4, 5)
    assert math.isclose(area_of(t), 6.0)

def test_triangle_is_right():
    t = Triangle(3, 4, 5)
    assert t.is_right()

def test_invalid_circle():
    import pytest
    with pytest.raises(ValueError):
        Circle(0)

def test_invalid_triangle():
    with pytest.raises(ValueError):
        Triangle(1, 2, 3)
