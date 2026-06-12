class Calc:
    def __init__(self,no1,no2):
        self.no1=no1
        self.no2=no2

    def add(self):
        print("Add =",self.no1+self.no2)

    def sub(self):
        print("Sub =",self.no1-self.no2)

class User:
    def __init__(self):
        cal=Calc(10,2)
        cal.add()
        cal.sub()

u=User()