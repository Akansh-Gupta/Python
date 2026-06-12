class Test:
    def __int__(self,*a):
        for i in a:
            print(i,end=' ')
        print()

test = Test()
test = Test(10)
test = Test(10,20)
test = Test(10,20,30)
test = Test(10,20,30,40)