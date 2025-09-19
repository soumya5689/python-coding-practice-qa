#Abstarct class vs Interface

from abc import ABC, abstractmethod

class Payment(ABC):
    def pay(self, amount):
        pass

class creditCard(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using credit card")

class UPI(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using UPI")

obj = UPI()
obj.pay(500)