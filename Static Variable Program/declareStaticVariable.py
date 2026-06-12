class Student:
    no1=10                      # (i) General declaration within the class directly
    def __init__(self):         # constructor
        no2=20                  # local variable
        self.no3=30             # instance variable
        Student.no4=40          # (ii) Inside constructor using class name

    def show1(self):            # instance method
        Student.no5=50          # (iii) Inside method using class name

    @staticmethod
    def show2():                # static method
        Student.no6=60          # (iv) Inside static method using class name

    @classmethod
    def show3(cls):             # class method
        Student.no7=70          # (v) Inside class method by using class name
        cls.no8=80              # or cls variable

print(Student.__dict__)

s1=Student()
print(Student.__dict__)

s1.show1()
print(Student.__dict__)

Student.show2()
print(Student.__dict__)

Student.show3()
print(Student.__dict__)