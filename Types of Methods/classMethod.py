class Student:
    count=0
    def __init__(self):
        Student.count=Student.count+1

    @classmethod
    def countObjectCreated(cls):
        print("Total objects created =",cls.count)

s1=Student()
s2=Student()
s3=Student()
Student.countObjectCreated()

s4=Student()
s5=Student()
Student.countObjectCreated()