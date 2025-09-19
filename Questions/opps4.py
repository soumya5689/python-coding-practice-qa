#Polymorphism

class Bird:
    def fly(self):
        print("Some birds can fly")
    
class Sparrow(Bird):
    def fly(self):
        print("sparrow flies high")

class Ostrich(Bird):
    def fly(self):
        print("ostrich cannot fly")

birds = [Sparrow(), Ostrich()]
for bird in birds:
    bird.fly()