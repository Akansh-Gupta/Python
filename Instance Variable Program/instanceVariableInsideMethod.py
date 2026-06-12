class Student:
    def __init__(self):
        self.rollNo=101
        self.name="Amit"

    def mark(self):
        self.marks= 92

s1=Student()
print("Roll No :",s1.rollNo)
print("Name :",s1.name)

s1.mark()
print("Marks :",s1.marks)