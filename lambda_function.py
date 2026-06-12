print("Without  lambda function :")
def cube(no):
	c=no*no*no
	return c
print(cube(3))

print("-------------------------")
print("With lambda function :")
cubeTotal= lambda a:a*a*a
print("Cube=",cubeTotal(2))

print("--------------------------")
sum=lambda no1,no2 :no1+no2
print("Sum=",sum(10,2))