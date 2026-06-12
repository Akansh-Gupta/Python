class Test:
    def add(self,no1,no2):
        print("Add 2 nos =",no1+no2)

    def add(self,no1,no2,no3):
        print("Add 3 nos =",no1+no2+no3)

    def add(self,no1,no2,no3,no4):
        print("Add 4 nos =",no1+no2+no3+no4)    # only this last method is considered

test=Test()

#test.add(10,2)     Error
#test.add(10,2,3)   Error

test.add(10,2,3,1)  # This will work because its declaration is last
