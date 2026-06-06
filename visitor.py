# Простые классы элементов (фигуры)
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def accept(self, visitor):
        visitor.visit_circle(self)

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def accept(self, visitor):
        visitor.visit_rectangle(self)

# Конкретная задача (вычисляет площадь)
class Area:
    def visit_circle(self, circle):
        area = 3.14 * circle.radius * circle.radius
        print(f"Площадь круга: {area}")

    def visit_rectangle(self, rect):
        area = rect.width * rect.height
        print(f"Площадь прямоугольника: {area}")

def main():
    figures = [Circle(10), Rectangle(5, 5)] 
    visitor = Area()

    for figure in figures:
        figure.accept(visitor)


if __name__ == "__main__":
    main()