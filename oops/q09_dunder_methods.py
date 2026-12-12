# PSEB AI Web Engineering - OOP
# Q9: Dunder (magic) methods
# Muhammad Shahbaz - IUB (SE 4M)
#
# Dunder methods start and end with double underscores.
# __str__ controls printing, __add__ controls the + operator
# and __eq__ controls the == comparison.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return "Point(" + str(self.x) + ", " + str(self.y) + ")"

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


if __name__ == "__main__":
    p1 = Point(2, 3)
    p2 = Point(4, 5)
    p3 = Point(2, 3)

    print("p1 =", p1)            # uses __str__
    print("p2 =", p2)
    print("p1 + p2 =", p1 + p2)  # uses __add__
    print("p1 == p2:", p1 == p2) # uses __eq__
    print("p1 == p3:", p1 == p3)
