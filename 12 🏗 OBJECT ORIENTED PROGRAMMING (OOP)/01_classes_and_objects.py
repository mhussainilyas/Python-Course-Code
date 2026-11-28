class Student:
    roll_no = 0
    name = ""
    gender = ""
    age = 0

    def set_details(self, roll_no: int, name: str, gender: str, age: int) -> None:
        self.roll_no = roll_no
        self.name = name
        self.gender = gender
        self.age = age

    def set_input_details(self) -> None:
        self.roll_no = int(input("Enter your rollno: "))
        self.name = input("Enter your name: ")
        self.gender = input("Enter your gender: ")
        self.age = int(input("Enter your age: "))

    def show_details(self) -> None:
        print(f"Roll no is = {self.roll_no}")
        print(f"Name is = {self.name}")
        print(f"Gender is = {self.gender}")
        print(f"Age is = {self.age}")


student1 = Student()
student1.set_details(595, "HSN", "male", 21)
student1.show_details()

student1 = Student()
student1.set_details(596, "JVR", "female", 17)
student1.show_details()
