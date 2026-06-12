print("write() :")
f=open("abc.txt","w")
f.write("Hello...")
f.write("Student...")
f.write("Data written in file...")
f.close()

print("----------------------------------------------------")
print("writelines() :")
l=["amit\n","surbhi\n","pavan\n","naveen\n"]
f=open("abc1.txt","a")
f.writelines(l)

print("List data written in files :")
f.close()