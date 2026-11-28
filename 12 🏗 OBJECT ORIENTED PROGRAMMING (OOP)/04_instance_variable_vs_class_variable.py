class Student:
    # Class Variable
    institute = "GHS School, Kot Lakhpat, Lahore"

    def __init__(self, name: str) -> None:
        # Instance Variable
        self.name = name


s1 = Student("Hussain")
s2 = Student("Suleman")

print(s1.name)
print(s2.name)

print(s1.institute)
print(s2.institute)
print(Student.institute)

Student.institute = "Riphah International College"

print(s1.institute)
print(s2.institute)
print(Student.institute)

s1.institute = "The University of Punjab"

print(s1.institute)
print(s2.institute)
print(Student.institute)
