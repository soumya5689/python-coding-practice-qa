#Abstraction

from abc import ABC , abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Bike(Vehicle):
    def start(self):
        print("Bike start with kick or self")

class Car(Vehicle):
    def start(self):
        print("car start with button")

bike = Bike()
car = Car()
bike.start()
car.start()

