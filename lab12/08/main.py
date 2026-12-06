class Point:
    count = 0

    def __init__(self, x, y):
        Point.count += 1
        self.num = Point.count
        self.x = x
        self.y = y

    def __str__(self):
        return 'P' + str(self.num) + '(' + str(self.x) + ',' + str(self.y) + ')'


class Rectangle:
    def __init__(self, top_left, bottom_right):
        self.top_left = top_left
        self.bottom_right = bottom_right

    def __str__(self):
        return ('Rectangle: top left' + str(self.top_left) + ', bottom right ' + str(self.bottom_right))

a = Point(0, 10)
b = Point(10, 0)
r1 = Rectangle(a, b)
print(r1)

c = Point(-5, 5)
d = Point(5, -5)
r2 = Rectangle(c, d)
print(r2)