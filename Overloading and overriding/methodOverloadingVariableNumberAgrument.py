class Test:
    def add(self, *no):
        total = 0
        for x in no:
            total += x
        print("Total =",total)

test=Test()
test.add()
test.add(10)
test.add(10,2)
test.add(10,2,3)
test.add(10,2,3,1)