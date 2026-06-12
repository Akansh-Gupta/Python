print("Global Variable :")
a=10        #global variable

def fun1():
	print(a)

def fun2():
	print(a)

print(a)
fun1()
fun2()

print("---------------------------------")
print("Local variable :")
def fun1():
	a=10	#local variable
	print(a)
#def fun2():
#	print(a)  //NameError : local variable cannot be accessed outside th eblock or function

fun1()