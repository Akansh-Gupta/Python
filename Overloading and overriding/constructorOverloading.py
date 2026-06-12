class Test:
    def __init__(self):
        print("Non argument cons...")

    def __int__(self,no1,no2):
        print("2 argument cons...")

    def __init__(self,no1):
        print("1 argument cons...")     # Only the last defined constructor will be considered

#test1 = Test()     // Error

test2=Test(10)

#test3 = Test()     // Error
