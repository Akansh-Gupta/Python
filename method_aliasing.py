def add(no1,no2):
	print("Addition= ",no1+no2)

sum=add
add(10,2)
sum(20,5)

print("------------------------------")

del add
add(10,2) #name "add" is not defined
sum(10,2)