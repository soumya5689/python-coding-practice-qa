#Class and objects

#class defination
class Car:
    #constructor
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    #method
    def show_details(self):
        print(f"car: {self.brand} {self.model}")
    

#create objects
car1 = Car("toyota", "Corolla")
car2 = Car("Tesla", "Model S")

car1.show_details()
car2.show_details()