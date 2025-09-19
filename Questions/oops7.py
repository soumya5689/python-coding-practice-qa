#Destructor in Python
class Demo:
    def __init__(self):
        print("Object destroyed")

obj = Demo()
del obj

#Method overloading
class Math:
    def add(self, a, b=0, c=0):
        return a+b+c
    
m = Math()
print(m.add(5))
print(m.add(5,10))
print(m.add)