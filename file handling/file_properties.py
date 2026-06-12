f=open("abc1.txt","r")

print("File Name :",f.name)
print("File open in mode :",f.mode)
print("Is file readable :",f.readable())
print("Is file writable :",f.writable())
print("Is file closed :",f.closed)

f.close
print("Is file closed :",f.closed)