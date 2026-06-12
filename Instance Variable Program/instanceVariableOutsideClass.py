class Student:
    def __init__(self):
        self.rollNo=101
        self.name="Meena"
    def detail(self):
        self.city="Delhi"

s1=Student()
s2=Student()
s3=Student()

s1.detail()
s1.marks=60

s2.detail()

print(s1.__dict__)
print(s2.__dict__)
print(s3.__dict__)