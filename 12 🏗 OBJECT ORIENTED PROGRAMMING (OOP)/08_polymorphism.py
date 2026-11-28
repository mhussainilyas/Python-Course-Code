# ==============
#   Example 01
# ==============


class Dog:
    def speak(self):
        print("barking...")


class Cat:
    def speak(self):
        print("meowww...")


class Cow:
    def speak(self):
        print("mooo...")


animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.speak()


# ==============
#   Example 02
# ==============


class Shape:
    def area(self):
        return 0


class Rectangle(Shape):
    def __init__(self, h, w):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r**2


shapes = [Rectangle(10, 5), Circle(6), Rectangle(4, 9)]

for shape in shapes:
    print(shape.area())


# ===============================
#   Polymorphism with Functions
# ===============================


def describe(obj):
    obj.describe()


class Book:
    def __init__(self, title):
        self.title = title

    def describe(self):
        print(f"Book = {self.title}")


class Movie:
    def __init__(self, title):
        self.title = title

    def describe(self):
        print(f"Movie = {self.title}")


items = [Book("Python"), Movie("Inception")]

for item in items:
    describe(item)
