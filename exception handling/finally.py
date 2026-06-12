import os
print("Code start")
try:
	no1=int(input("Enter first no. :"))
	no2=int(input("Enter second no. :"))
	res=no1/no2
	os._exit(0)

except ZeroDivisionError as msg:
	print("Exception description :",msg)
finally:
	print("Finally block")

print("Code end...")