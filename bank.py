class Bank:
    def __init__(self,Balance):
        self.__Balance=Balance

    def display(self):
        print("bank balace:",self.__Balance)
    
    def get_Balance(self):
        return self.__Balance

    def set_Balance(self,Balance):
        try:

            if Balance<=0:
                self.__Balance=Balance
                print("can not be negative")
        except ValueError as e:
            print("Error:",e)
        
        else:
                ("invalid balace")

    def deposite(self,amount):

        self.__Balance=self.__Balance+amount
        print("amount credited")
        
    def withdrawal(self, amount):
        try:
            if amount >= self.__Balance:
                    raise ValueError("Insufficient balance")
                    self.__Balance = self.__Balance - amount
                    print("Amount withdrawn")
            
        except ValueError as e:
            print("Error",e)
        else:
            print("Amount withdrawn successfully")
b1=Bank(4000)
print("original bank balance:",b1.get_Balance())
b1.set_Balance(30000)
print("updated balance:",b1.get_Balance())

b1.display()
b1.set_Balance(2000)
b1.deposite(6000)
print(" balance:",b1.get_Balance())
b1.withdrawal(1000)
print("final balance:",b1.get_Balance())