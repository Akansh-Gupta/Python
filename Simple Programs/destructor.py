import time
class test:
    def __init__(self):
        print("Test class object memory allocated...")

    def __del__(self):
        print("Clean up operation done...")

t = test()
t = None
time.sleep(5)
print("Application ends...")