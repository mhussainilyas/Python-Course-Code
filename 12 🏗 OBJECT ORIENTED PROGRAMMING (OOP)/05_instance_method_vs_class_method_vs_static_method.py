# ===================
#   Instance Method
# ===================


class Student:
    def __init__(self, name: str, marks: list[int]) -> None:
        self.name = name
        self.marks = marks

    # Instance Method
    def average_marks(self) -> float:
        return sum(self.marks) / len(self.marks)


s1 = Student("Hussain", [87, 76, 82])
print(s1.average_marks())

# ================
#   Class Method
# ================


class Employee:
    total_emp = 0

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Employee.total_emp += 1

    # Class Method
    @classmethod
    def get_total_emp(cls):
        return cls.total_emp

    # Class Method
    @classmethod
    def from_string(cls, data):
        name, age = data.split(",")
        return cls(name, int(age))


e1 = Employee("HSN", 21)
e2 = Employee("JVR", 17)
print(Employee.get_total_emp())

e3 = Employee.from_string("Hussain,20")
print(f"e3 name = {e3.name} and e3 age = {e3.age}")
print(Employee.get_total_emp())

# =================
#   Static Method
# =================


class MathUtils:
    # Static Method
    @staticmethod
    def is_even(number):
        return number % 2 == 0

    # Static Method
    @staticmethod
    def square(number):
        return number**2

print(MathUtils.is_even(10))
print(MathUtils.square(5))