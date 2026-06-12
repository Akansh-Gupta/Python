class Student:
    no1=10

    def __init__(self):
        print("Inside Constructor :")
        print(Student.no1)
        print(self.no1)

    def show1(self):
        print("Inside instance method :")
        print(Student.no1)
        print(self.no1)

    @staticmethod
    def show2():
        print("Inside static method :")
        print(Student.no1)

    @classmethod
    def show3(cls):
        print("Inside class method :")
        print(cls.no1)

print("Outside class using class name :")
print(Student.no1)

s1=Student()
s1.show1()
Student.show2()
Student.show3()

print("Outside class using object reference :")
print(s1.no1)