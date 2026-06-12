print("Code start")
try:
	no1=int(input("Enter first no. :"))
	no2=int(input("Enter second no. :"))
	res=no1/no2
	print(res)
except ZeroDivisionError:
	print("Second no. cannot be zero...")
print("Code end...")