class Test:
    def add(self,no1=None,no2=None,no3=None):
        if no1!=None and no2!=None and no3!=None:
            print("Add 3 nos =",no1+no2+no3)
        elif no1!=None and no2!=None:
            print("Add 2 nos =",no1+no2)
        elif no1!=None:
            print("Add 1 no =",no1)
        else:
            print("Provide 2 or 3 numbers....")

test=Test()
test.add()
test.add(10)
test.add(10,20)
test.add(10,20,30)