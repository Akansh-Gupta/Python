u=l=d=s=sp=0

str=input("Enter the string:")
for x in str:
	if x.isupper():
		u+=1
	elif x.islower():
		l+=1
	elif x.isdigit():
		d+=1
	elif x.isspace():
		s+=1
	else:
		sp+=1
print("Total upper case letters:",u)
print("Total lower case letters:",l)
print("Total special letters:",sp)
print("Total spaces:",s)
print("Total digits:",d)