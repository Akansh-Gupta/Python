list1=["red","black","blue"]
list2=["white","yellow"]
print(list1)
print(list2)

list1.extend(list2)
print(list1)
list2.extend(["Orange"])
print(list2)

list2.extend("grey")
print(list2)

list2.extend(list(range(0,10,1)))