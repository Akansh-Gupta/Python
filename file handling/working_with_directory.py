print("To know current working directory :")
import os

cwd=os.getcwd()
print("Current working directory =",cwd)

print("------------------------------------")
print("To create new directories or sub-directories :")

os.mkdir("Subfolder")
print("Sub folder created...")

os.makedirs("subfolder/subfolder1")
print("Sub folder1 created inside subfolder...")

print("------------------------------------")

os.mkdir("NewSubfolder")
print("Sub folder created")

os.makedirs("NewSubfolder/subfolder1/subfolder2")
print("Sub folder2 created inside sub folder1 and sub folder1 created inside subfolder...")

print("------------------------------------")
print("To remove existing directory :")

os.removedirs("NewSubfolder/subfolder1/subfolder2")
print("Sub folder,sub folder1, sub folder2 are all deleted...")

os.makedirs("NewSubfolder/subfolder1/subfolder2")
os.rmdir("NewSubfolder/subfolder1/subfolder2")
print("Sub folder2 deleted...")

print("------------------------------------")
print("To rename directory :")

os.mkdir("program")
os.rename("program","programming codes")
print("Directory renamed...")

