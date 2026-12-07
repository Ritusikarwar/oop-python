from abc import ABC,abstractmethod
class Bank(ABC):

    @abstractmethod
    def database(self):
        pass

class sbi(Bank):
    def passw(self):
        print("SBI password is set")
    def database(self):
        print("SBI database is connected")

        
b= print(sbi())