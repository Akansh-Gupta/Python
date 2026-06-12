def outer():
	print("Outer method is start...")
	def inner():
		print("Inner method executed...")
	print("Outer method ends.....")
	inner()

outer()
#inner()  --NameError

print("------------------------")
outer()
f1=outer()
print(f1)
print(outer())