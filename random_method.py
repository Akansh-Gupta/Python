print("random() :")
from random import *
for no in range(5):
	print(random())

print("-------------------------------------")
print("randint() :")
from random import *
for no in range(5):
	print(randint(1,100))

print("-------------------------------------")
print("uniform() :")
from random import *
for no in range(5):
	print(uniform(1,10))

print("-------------------------------------")
print("randrange() :")
from random import *
for no in range(5):
	print(randrange(10))
for no in range(5):
	print(randrange(1,11))
for no in range(5):
	print(randrange(1,11,2))