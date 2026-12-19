from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class Creditcard(Payment):
    def pay(self,amount):
        print("Paid:", amount, "using Credit Card")

class PayPal(Payment):
    def pay(self,amount):
        print("Paid", amount, "using paypal")

payment1= Creditcard()
payment2= PayPal()

payment1.pay(500)
payment2.pay(1000)

