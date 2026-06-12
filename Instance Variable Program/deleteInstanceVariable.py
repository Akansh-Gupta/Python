class Student:
    def __init__(self):
        self.rollNo=101
        self.name="Meena"

    def delRollNo(self):
        del self.rollNo                 # deleting instance variable inside class

s1=Student()
s2=Student()

print(s1.__dict__)
print(s2.__dict__)

s1.delRollNo()
del s2.name                              # deleting instance variable outside class

print(s1.__dict__)
print(s2.__dict__)