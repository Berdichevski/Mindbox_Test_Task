# Площадь круга и треугольника

Небольшое тестовое задание на Python. Площадь круга считается по радиусу, площадь треугольника по трём сторонам. Класс `Triangle` также определяет, есть ли у треугольника прямой угол.

```python
from shapes import Triangle, area_of

triangle = Triangle(3, 4, 5)
print(area_of(triangle))   # 6.0
print(triangle.is_right())  # True
```

## Тесты

```bash
python -m pip install pytest
python -m pytest -q
```

В [test_shapes.py](test_shapes.py) пять тестов. Они проверяют расчёт площади, прямой угол, нулевой радиус и стороны, из которых треугольник составить нельзя.
