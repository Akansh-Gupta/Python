print("Empty set :")
s1={}
print(s1)
print(type(s1))
s1=set({})
print(s1)
print(type(s1))
print("----------------------------------")
print("Set creation :")
s1={10}
print(s1)
print(type(s1))
s2={10,}
print(s2)
print(type(s2))
s3={10,20,30}
print(s3)
print(type(s3))
print("----------------------------------")
print("Set creation using set() :")
list=[10,50,10,40,60,10]
s1=set(list)
print(list)
print(s1)
print(type(s1))
s2=set(range(5))
print(s2)