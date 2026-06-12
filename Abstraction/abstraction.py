from abc import ABC,abstractmethod

class shape(ABC):
    @abstractmethod
    def area(self):
        pass

class circle(shape):
    def area(self):
        print("Area = 3.14 * r * r")

class square(shape):
    def area(self):
        print("Area = length * length")

class rectangle(shape):
    def area(self):
        print("Area = length * breadth")

s=circle()
s.area()

s=rectangle()
s.area()

s=square()
s.area()