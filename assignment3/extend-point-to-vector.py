# Task 5
import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return False

        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def distance_to(self, other):
        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2
        )


class Vector(Point):
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        return Vector(
            self.x + other.x,
            self.y + other.y
        )


# Demonstrate Point
p1 = Point(1, 2)
p2 = Point(4, 6)
p3 = Point(1, 2)

print("Points:")
print(p1)
print(p2)

print("\nEquality:")
print(p1 == p2)
print(p1 == p3)

print("\nDistance:")
print(p1.distance_to(p2))

# Demonstrate Vector
v1 = Vector(2, 3)
v2 = Vector(5, 7)

print("\nVectors:")
print(v1)
print(v2)

v3 = v1 + v2

print("\nVector Addition:")
print(v3)

print("\nVector Equality:")
print(v1 == Vector(2, 3))