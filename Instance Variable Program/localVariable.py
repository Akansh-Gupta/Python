class Student:
    def __init__(self):
        self.rollNo=101
        self.name="Meena"
        city="Noida"
        print(city)

    def detail(self):
        self.marks=90
        city="Delhi"
        print(city)

s1=Student()
s1.detail()
print(s1.__dict__)