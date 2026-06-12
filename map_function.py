print("Without lambda function :")
def square(no):
	return no*no

l1=[1,2,3,4,5,6,7,8,9,10]
l2=list(map(square,l1))
print(l2)
print("------------------------------------")
print("With lambda function :")
l3=list(map(lambda x : x*x,l1))
print(l3)
l3=list(map(lambda x : x*2,l2))
print(l3)