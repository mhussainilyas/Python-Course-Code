# =====================
#   Basic Inheritance
# =====================


class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print(f"{self.name} is speaking!")


class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking!")


a1 = Animal("Lossi", 7)
a1.speak()
# a1.bark() # AttributeError

d1 = Dog("Tomy", 4)
d1.speak()
d1.bark()


# =====================
#   Method Overriding
# =====================


class Animal1:
    def __init__(self, name):
        self.name = name

    def sound(self):
        print(f"{self.name} is speaking...")


class Dog1(Animal1):
    def sound(self):
        print(f"{self.name} is barking...")


d1 = Dog1("Tomy")
d1.sound()


# ========================
#   The super() Function
# ========================


class Animal2:
    def __init__(self, name):
        self.name = name

    def sound(self):
        print(f"{self.name} is speaking...")


class Dog2(Animal2):
    def sound(self):
        super().sound()
        print(f"{self.name} is barking...")


d1 = Dog2("Tommy")
d1.sound()


# =========================
#   Using super() in init
# =========================


class Vahicle:
    def __init__(self, brand):
        print("This is Vahicle constructor")
        self.brand = brand


class Bike(Vahicle):
    def __init__(self, brand, fuel):
        print("This is Bike constructor")
        super().__init__(brand)
        self.fuel = fuel

    def display(self):
        print(f"You've a {self.brand} bike with fuel type {self.fuel}.")


b1 = Bike("Honda 70", "petrol")
b1.display()


# ======================
#   Single inheritance
# ======================


class Employee:
    def __init__(self, name):
        self.name = name


class Developer(Employee):
    def __init__(self, name, passion):
        super().__init__(name)
        self.passion = passion

    def display(self):
        print(f"I'm {self.name} and my passion is {self.passion}.")


d1 = Developer("Hussain", "Developer")
d1.display()


# ==========================
#   Multilevel inheritance
# ==========================


class Animal3:
    def breathe(self):
        print("Animal is breathing...")


class Mammal(Animal3):
    def feed_young(self):
        print("Feeding young...")


class Dog3(Mammal):
    def bark(self):
        print("Barking...")


d1 = Dog3()
d1.breathe()
d1.feed_young()
d1.bark()


# ============================
#   Hierarchical Inheritance
# ============================


class Animal4:
    def __init__(self, name):
        self.name = name

    def breathe(self):
        print(f"{self.name} is breathing...")


class Dog4(Animal4):
    def bark(self):
        print("barking!")


class Cat4(Animal4):
    def meow(self):
        print("meowww!")


class Cow4(Animal4):
    def moo(self):
        print("mooo!")


dog = Dog4("Rex")
cat = Cat4("Whiskers")
cow = Cow4("Bessie")

dog.breathe()
cat.breathe()
cow.breathe()


# ========================
#   Multiple Inheritance
# ========================


class Flyer:
    def fly(self):
        print("flying...")


class Swimmer:
    def swim(self):
        print("swimming...")


class Duck(Flyer, Swimmer):
    def quack(self):
        print("quack!!!")


d = Duck()
d.fly()
d.swim()
d.quack()


# =======================
#   The Diamond Problem
# =======================
# The shape of the problem
#       A
#     /  \
#   B     C
#    \   /
#      D


class A:
    def hello(self):
        print("Hello from A")


class B(A):
    def hello(self):
        print("Hello from B")


class C(A):
    def hello(self):
        print("Hello from C")


class D(B, C):
    pass


d = D()
d.hello()

# Method Resolution Order (MRO)
# The MRO is the order in which Python searches classes when looking up a method.
print(D.__mro__)
print(D.mro())
