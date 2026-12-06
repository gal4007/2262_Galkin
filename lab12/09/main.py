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


def area(self):
	width = abs(self.bottom_right.x - self.top_left.x)
	height = abs(self.top_left.y - self.bottom_right.y)
	return width * height

r_old = Rectangle(Point(0, 10), Point(10, 0))

Rectangle.area = area


r_new = Rectangle(Point(-5, 5), Point(5, -5))
print(r_old, ' area', r_old.area())   
print(r_new, ' area', r_new.area())   

r3 = Rectangle(Point(1, 4), Point(4, 1))
print(r3, ' area', r3.area())         

















