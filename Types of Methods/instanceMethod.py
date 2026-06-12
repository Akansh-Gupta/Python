class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def show(self):                     # instance method
        print("Student Name =",self.name)
        print("Student marks =",self.marks)

    def grade(self):
        if self.marks>=80:
            print("Grade A")
        elif self.marks>=65:
            print("Grade B")
        elif self.marks>=50:
            print("Grade C")
        else:
            print("Fail")

no=int(input("Enter No. of student :"))
for i in range(no):
    name=input("Enter name :")
    marks=int(input("Enter marks :"))
    s=Student(name,marks)
    s.show()
    s.grade()
    print()