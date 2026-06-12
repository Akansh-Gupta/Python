print("Without lambda function :")
def isEven(no):
	if no%2==0:
		return True
	else:
		return False
l1=[0,5,10,15,20,25,30]
l2=list(filter(isEven,l1))
print(l2)

print("--------------------------")
print("With lambda function :")
l3=list(filter(isEven,l1))
print(l3)