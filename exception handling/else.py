print("Code start...")
no1=no2=0
try:
	no1=int(input("Enter first no. :"))
	no2=int(input("Enter second no. :"))
	res=no1/no2
except ZeroDivisionError as msg:
	print("Error description :",msg)
else:
	print("Division=",res)
finally:
	print("Finally block executed")

print("Code end...")