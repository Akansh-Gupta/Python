class Parent:
    def property(self):
        print("Home + money + gold + car + other")

    def marriage(self):
        print("Arrange marriage")

class Child1(Parent):
    pass

class Child2(Parent):
    def marriage(self):
        print("Love marriage")

Anu = Child1()
Anu.property()
Anu.marriage()

Abhinandan = Child2()
Abhinandan.property()
Abhinandan.marriage()


print("----------------------------------------------------------------------")

class Scooter:
    def start(self):
        print("With Kick")

class Scooty(Scooter):
    def start(self):
        super().start()
        print("With button press")

vespa = Scooter()
vespa.start()

activa = Scooty()
activa.start()
