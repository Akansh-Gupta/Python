import math
print(math.sqrt(3))
print(math.pi)

print("----------------------------")
print("Module aliasing :")
import math as m
print(m.sqrt(3))
print(m.pi)

print("----------------------------")
print("Selective module access :")
from math import sqrt,pi
r=16
print("Area of circle= ",pi*r*r)
print("Square root= ",sqrt(r))
print(pi)