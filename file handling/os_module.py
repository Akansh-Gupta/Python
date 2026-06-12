import os,sys
filename=input("Enter file name you want to read from :")
if os.path.isfile(filename):
	f=open(filename,"r")
	print(f.read())
	f.close()
else:
	print("File doesn't exist")
	sys.exit(0)