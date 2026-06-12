from abc import ABC,abstractmethod

class RBI(ABC):
    @abstractmethod
    def interest(self):
        pass

class PNB(RBI):
    def interest(self):
        print("Interest rate in PNB = 8%")

class SBI(RBI):
    def interest(self):
        print("Interest rate in SBI = 7%")

user1 = PNB()
user1.interest()

user2 = SBI()
user2.interest()