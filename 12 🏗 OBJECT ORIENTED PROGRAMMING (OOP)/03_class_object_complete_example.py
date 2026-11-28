class Student:
    def __init__(self, roll_no: int, name: str, marks: list[int]) -> None:
        self.roll_no: int = roll_no
        self.name: str = name
        self.marks: list[int] = marks

    def total_marks(self) -> int:
        return sum(self.marks)

    def average_marks(self) -> float:
        return sum(self.marks) / len(self.marks)

    def grade(self) -> None:
        avg = self.average_marks()
        if avg >= 90:
            print("Grade: A+")
        elif avg >= 80:
            print("Grade: A")
        elif avg >= 70:
            print("Grade: B")
        elif avg >= 60:
            print("Grade: C")
        elif avg >= 50:
            print("Grade: D")
        elif avg >= 40:
            print("Grade: E")
        else:
            print("Grade: F")


student1 = Student(595, "HSN", [87, 76, 82])
student2 = Student(596, "JVR", [92, 95, 86])

print(f"total marks of student1 = {student1.total_marks()}")
print(f"total marks of student2 = {student2.total_marks()}")

print(f"average marks of student1 = {student1.average_marks():.2f}")
print(f"average marks of student2 = {student2.average_marks():.2f}")

student1.grade()
student2.grade()
