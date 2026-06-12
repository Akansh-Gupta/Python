a="hello"
b="student"
c=a+b
print("{}+{}={}".format(a,b,c))
print("{0}+{1}={2}".format(a,b,c))
print("{1}+{0}={2}".format(a,b,c))
print("{x}+{y}={z}".format(x=a,y=b,z=c))
print("{x}+{y}={z}".format(y=a,x=b,z=c))