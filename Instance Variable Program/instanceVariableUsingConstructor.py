class Student:
    def __init__(self):   # constructor
        self.rollNo = 101
        self.name = "Ravi"
        self.marks = 78
    def display(self):
        print("Roll No :", self.rollNo)
        print("Name :", self.name)
        print("Marks :", self.marks)

print("Separate printing :")
s1 = Student()
print(s1.rollNo)
print(s1.name)
print(s1.marks)

print("-------------------------------------")
print("Printing using dictionary :")
print(s1.__dict__)

print("-------------------------------------")
print("Printing using function :")
s1.display()