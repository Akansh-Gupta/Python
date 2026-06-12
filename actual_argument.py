def inputData(name,age):
	print("Name= ",name)
	print("Age= ",age)

print("Positional Argument :")
inputData("Neha",45)
#inputData(45,"Neha") --Changing order, changed the output
#inputData("Neha")  --Error - as number of positional agrument and Formal argument are not #matched

print("----------------------")
print("Keyword argument :")
inputData(name="Neha",age=45)
inputData(age=45,name="Neha")

print("----------------------")
print("Default argument :")
def inputData(name="guest",age=21,marks=0):
	print("Name= ",name)
	print("Age= ",age)
	print("Marks= ",marks)
inputData()
inputData("Anu",21)

print("----------------------")
print("Varubale length argument :")
def sum(*no):
	total=0
	for n in no:
		total=total+n
	print("Total=",total)
sum(10)
sum(10,1)
sum(10,1,2)
sum()