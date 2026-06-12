print("Sorting in ascending order :")
tuple1=30,50,20,10,40,20
print(tuple)

tuple2=sorted(tuple1)
print(tuple2)
print(type(tuple2))

tuple3=tuple(sorted(tuple1))
print(tuple3)
print(type(tuple3))

print("------------------------------")
print("Sorting in descending order :")
tuple2=sorted(tuple1,reverse=True)
print(tuple2)
print(type(tuple2))

tuple3=tuple(sorted(tuple1,reverse=True))
print(tuple3)
print(type(tuple3))