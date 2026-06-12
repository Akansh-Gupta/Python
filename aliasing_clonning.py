print("Aliasing :")
list=[10,20,30]
list2=list
print(list)
print(list2)
print(".......................")
list2[1]=200
print(list)
print(list2)
print("-------------------------------------")
print("clonning using copy() :")
list=[10,20,30]
list2=list.copy()
print(list)
print(list2)
print(".......................")
list2[1]=200
print(list)
print(list2)
print("-------------------------------------")
print("clonning using slice operator(:) :")
list=[10,20,30]
list2=list[:]
print(list)
print(list2)
print(".......................")
list2[1]=200
print(list)
print(list2)