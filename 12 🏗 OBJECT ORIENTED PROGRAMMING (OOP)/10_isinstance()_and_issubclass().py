class Animal:
    pass


class Dog(Animal):
    pass


d = Dog()

# ==============================
#   isinstance(obj, ClassName)
# ==============================

print(isinstance(d, Dog))
print(isinstance(d, Animal))
print(isinstance(d, int))

# ==============================
#   issubclass(ClassA, ClassB)
# ==============================

print(issubclass(Dog, Animal))
print(issubclass(Dog, object))
print(issubclass(Animal, Dog))
