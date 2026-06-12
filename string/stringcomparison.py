s1=input("Enter 1st string:")
s2=input("Enter 2nd string:")
if s1==s2:
	print("Both are equal")
elif s1<s2:
	print("s2 is greater")
else:
	print("s1 is greater")


s3=input("Enter usertype:")
print(len(s3))
print(len(s3.strip()))
s4=s3.strip()
print(s2)

if(s4=="admin"):
	print("Hello Admin")
else:
	print("Hello User")