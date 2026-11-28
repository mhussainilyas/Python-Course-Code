# ===============================
#   Public Attributes (Default)
# ===============================


class Student:
    def __init__(self, name, age):
        self.name = name  # public
        self.age = age  # public


s1 = Student("Hussain", 21)
print(f"name = {s1.name}")
s1.age = 100
print(f"age = {s1.age}")

# ============================================
#   Protected Attributes (single underscore)
# ============================================


class BankAccount:
    def __init__(self, owner: str, balance: int) -> None:
        self.owner = owner  # public
        self._balance = balance  # protected (convention)

    def get_balance(self):
        return self._balance


acc1 = BankAccount("Hussain", 19000)
print(acc1.owner)
print(acc1._balance)


# ==========================================
#   Private Attributes (double underscore)
# ==========================================


class Bank:
    def __init__(self, owner, balance):
        self.owner = owner  # public
        self.__balance = balance  # private


acc1 = Bank("Hussain", 22000)
print(acc1.owner)
# print(acc1.__balance) # AttributeError


# =======================
#   Getters and Setters
# =======================


class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        if new_age < 0:
            raise ValueError("Age must be non-negative integer")
        self.__age = new_age


p1 = Person("Hussain", 21)
print(p1.get_age())
p1.set_age(20)
print(p1.get_age())
# p1.set_age(-10) # ValueError


# ===============================================
#   The @property Decorator (Getter and Setter)
# ===============================================


class User:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, new_age):
        if new_age < 0:
            raise ValueError("Age can't be negative")
        self.__age = new_age

    @age.deleter
    def age(self):
        print("Age is being deleted!")
        del self.__age


user1 = User("Hussain", 21)

print(f"age is = {user1.age}")

user1.age = 20
print(f"age is = {user1.age}")

del user1.age