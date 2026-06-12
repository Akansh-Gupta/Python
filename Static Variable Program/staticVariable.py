class Student:
    a=10

    def __init__(self):
        self.b=20

s1=Student()
s2=Student()

print("S1 Static A=",s1.a,"Instance B= ",s1.b)
print("S2 Static A=",s2.a,"Instance B= ",s2.b)

Student.a=200

print("S1 Static A=",s1.a,"Instance B= ",s1.b)
print("S2 Static A=",s2.a,"Instance B= ",s2.b)

s1.a=800  #instance variable A will be created for s1

print("S1 Instance Variable A=",s1.a,"Instance B= ",s1.b)
print("S1 Static A=",Student.a,"Instance B= ",s1.b)
print("S2 Static A=",s2.a,"Instance B= ",s2.b)