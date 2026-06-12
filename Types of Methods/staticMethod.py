class Student:
    @staticmethod
    def add(x,y):
        print("Sum =",x+y)

    @staticmethod
    def prod(x,y):
        print("Product =",x*y)

Student.add(10,2)
Student.prod(20,4)