from mathematical_operation import add, a
print(a)
add(10,2)

#sub(10,2) // Error : function not imported

print("-----------------------------------------")
print("function_aliasing :")
from mathematical_operation import add as sum , a as x
print(x)
sum(10,2)