#getters and setters

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    @property
    def get_name(self):
        return self.name
    @get_name.setter
    def set_name(self, name):
        self.name = name

    @property
    def get_age(self):
        return self.age
    @get_age.setter
    def set_age(self, age):
        if age >= 0:
            self.age = age
        else:
            raise ValueError("Age cannot be negative")
        
p = Person("Alice", 30)
print(p.get_name) 
p.set_age = 35
p.set_age= -5
print(p.get_age) 

    