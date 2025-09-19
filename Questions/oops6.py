#Constructor

class Student:
    def __init__(self, name, age, roll_number):
        self.name = name
        self.age = age
        self.roll_number = roll_number
    
    def show(self):
        print(f"Name:{self.name}, Age:{self.age}, roll_number:{self.roll_number}")


s1 = Student("soumya", 22, 101)
s1.show()