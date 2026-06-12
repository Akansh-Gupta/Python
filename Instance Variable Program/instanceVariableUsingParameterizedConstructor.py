class Student:
    def __init__(self,rollNo,name,marks):   # parameterized constructor
        self.rollNo = rollNo
        self.name = name
        self.marks = marks
    def display(self):
        print("Roll No :", self.rollNo)
        print("Name :", self.name)
        print("Marks :", self.marks)
        print("----------------------------")

s1 = Student (101, "Amit", 70)
s2 = Student (102, "Bhumi", 77)

s1.display()
s2.display()