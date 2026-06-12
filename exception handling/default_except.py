print("Code start")
try:
	no1=int(input("Enter first no. :"))
	no2=int(input("Enter second no. :"))
	res=no1/no2
	print(res)

	str="Hello"
	print(str[8])
	print("try finished")

except ZeroDivisionError as msg:
	print("Exception description :",msg)
except IndexError as msg:
	print("Exception description :",msg)
except:
	print("Enter only valid input values...")

print("Code end...")