import math


def calculate_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Вычисляет евклидово расстояние между двумя точками на плоскости."""
    return math.hypot(x2 - x1, y2 - y1)


def calculate_triangle_area(a: float, b: float, c: float) -> float:
    """Вычисляет площадь треугольника по длинам трех сторон с помощью формулы Герона."""
    semi_perimeter = (a + b + c) / 2
    return math.sqrt(
        semi_perimeter * (semi_perimeter - a) * (semi_perimeter - b) * (semi_perimeter - c)
    )


def main():
    """Считывает координаты вершин треугольника и вычисляет его площадь."""
    x1, y1 = map(float, input("Введите координаты точки A (x1 y1) через пробел: ").split())
    x2, y2 = map(float, input("Введите координаты точки B (x2 y2) через пробел: ").split())
    x3, y3 = map(float, input("Введите координаты точки C (x3 y3) через пробел: ").split())
    
    side_ab = calculate_distance(x1, y1, x2, y2)
    side_bc = calculate_distance(x2, y2, x3, y3)
    side_ca = calculate_distance(x3, y3, x1, y1)
    
    area = calculate_triangle_area(side_ab, side_bc, side_ca)
    print(f"Площадь треугольника ABC: {area:.2f}")


if __name__ == "__main__":
    main()
