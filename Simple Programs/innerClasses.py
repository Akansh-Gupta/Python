class Outer:
    def __init__(self):
        print("Outer class object created...")

    def outerMethod(self):
        print("Outer class method called...")

    class Inner:
        def __init__(self):
            print("Inner class object created...")

        def innerMethod(self):
            print("Inner class method called...")

outer=Outer()
outer.outerMethod()
inner1=outer.Inner()
inner1.innerMethod()

inner2=Outer().Inner()
inner2.innerMethod()

Outer().Inner().innerMethod()