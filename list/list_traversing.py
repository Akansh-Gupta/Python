list=[10,20,30,2,90,50,5]
print("Using for loop :")
for x in list:
	print(x)
print("-------------------------------")
print("Using while loop :")
i=0
while i<len(list):
	print(list[i])
	i+=1
print("-------------------------------")
print("Updating list while traversing :")
i=0
print("Before updation :")
print(list)
while i<len(list):
	if(list[i]>20):
		list[i]=list[i]+10
	i+=1
print("After updation :")
print(list)