print("Global() method :")
a=10
def fun1():
	a=20
	print("Local a=",a)
	print("Global a=",globals()['a'])
def fun2():
	print("Global a=",a)
fun1()
fun2()

print("---------------------------------")
print("Global Keyword")
def fun3():
	global a   #declaring global variable inside a function
	a=20
	print(a)
def fun4():
	print(a)

fun3()
fun4()
print(a)