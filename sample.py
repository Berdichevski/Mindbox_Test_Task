from shapes import Circle, Triangle, area_of

c = Circle(3)
print("Площадь круга:", area_of(c))

t = Triangle(3, 4, 5)
print("Площадь треугольника:", area_of(t))
print("Прямоугольный?", t.is_right())
