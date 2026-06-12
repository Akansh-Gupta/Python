print("Code start...")

try:
	no1=int(input("Enter first no. :"))
	no2=int(input("Enter second no. :"))
	res=no1/no2

except ZeroDivisionError as msg:
	print("Error description :",msg)

try:
	str="Hello"
	print(str[8])
	print("Try finished...")

except IndexError as msg:
	print("Error description :",msg)