from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Rectangle(Shape):
    def __init__(self, l, b):
        self.l = l
        self.b = b

    def area(self):
        return self.l * self.b

    def perimeter(self):
        return 2 * (self.l + self.b)


# s1 = Shape() # Error
rec1 = Rectangle(10, 20)
print(f"perimeter = {rec1.perimeter()}")
print(f"area = {rec1.area()}")
