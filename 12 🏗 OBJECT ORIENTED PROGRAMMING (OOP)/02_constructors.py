class Student:
    def __init__(self, roll_no: int, name: str, gender: str, age: int) -> None:
        self.roll_no = roll_no
        self.name = name
        self.gender = gender
        self.age = age

    def show_details(self) -> None:
        print(f"rollNo = {self.roll_no}")
        print(f"name = {self.name}")
        print(f"gender = {self.gender}")
        print(f"age = {self.age}")


student1 = Student(595, "HSN", "male", 21)
student2 = Student(596, "JVR", "female", 17)
student1.show_details()
student2.show_details()
