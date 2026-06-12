data=input("Enter data you want to write in file :")

f=open("abc1.txt","w")
f.write(data)
f.close()

f=open("abc.txt","r")
f.seek(5)
print(f.read())
f.close()
print("----------------------------------------")

f=open("test.txt","r+")
print("The current cursor position :",f.tell())

f.seek(5)
print("The current cursor position :",f.tell())

f.write("Java")
print(f.read())
print("The current cursor position :",f.tell())

f.seek(0)
print("The current cursor position :",f.tell())
print("Data after modification :")
print(f.read())

f.close()