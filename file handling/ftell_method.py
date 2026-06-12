f=open("abc1.txt","r")
print("Total byte of the file :",f.tell())

print(f.read())
print("Total byte of the file :",f.tell())

f.close()

print("---------------------------------------------")

f=open("abc1.txt","r")
print("Total byte :",f.tell())

print(f.read(2))
print("Total byte :",f.tell())

print(f.read(3))
print("Total byte :",f.tell())

print(f.read())
print("Total byte :",f.tell())