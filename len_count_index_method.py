print("len() :")
list=[]
print(len(list))
if(len(list)!=0):
	for x in list:
		print(x)
	else:
		print("No Objects Found")
print("--------------------------------------------")
print("count() :")
list=[10,20,10,2,10,50,5]
print(list)
print(list.count(1))
print(list.count(10))
print("--------------------------------------------")
print("index() :")
list=[10,20,10,2,10,50,5]
print(list)
print(list.index(20))
print(list.index(10))