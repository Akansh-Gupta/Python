with open("abc1.txt","w") as f :
	f.write("hello1")
	f.write("hello2")
	f.write("hello3")
	print("Is file closed :",f.closed)

print("Is file closed :",f.closed)