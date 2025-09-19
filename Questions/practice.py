print("soumya")

#for commenting a single line

x = "sahoo"
y = "Soumya"
print (y  + "Kanta" + x)

x = y = z = "Soumya"
print(x)

fruits = ["orange","apple","banana"]
print(fruits[2])

x = "python"
y = "is"
z = "awesome"
print(x,y,z)

# lets learn how to create a function in python

x = "awesome"
def myFunc():
    print("Python is" + " " + x)
myFunc()

x = "soumya"
y = 24.6
z = 24

print(type(x))
print(type(y))
print(type(z))

#string details
a = "hello, world!"
print(a[1])

#loop in a string
for x in "banana":
    print(x, end = " ")

string = "To get something you need to work hard "
if "something" in string :
    print("Yes the character something is present in the string")
else :
    print("Not present in the string")

s = "Hello world"
print(s.lower())
print(s.upper())
print(s.strip())
print(s.split())


a = "apples are good for health and you should ate atleast one apple everyday at night"
print(a.count("apple"))


a = 200
b = 300

if b > a :
    print("b is greater then a")
else:
    print("a is greater then b")


mylist = ["banana", "apple", "orange", "watermillon", "cherry"]
mylist.append("guava")
print(mylist)

mylist1 = ["banana", "apple", "orange", ]
mylist2 = ["watermillon", "cherry", "cocanut"]
mylist1.extend(mylist2)
print(mylist1)

mylist = ["banana", "apple", "orange", "watermillon", "cherry"]
for x in mylist :
    print(x)

mylist = ["banana", "apple", "orange", "watermillon", "cherry"]
for i in range(len(mylist)):
    print(mylist[i])

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []
for x in fruits:
    if 'a' in x:
        newlist.append(x)
print(newlist) 


def myFunc(n):
    return abs(n - 50)

thislist = [100,50,65,40,45,36]
thislist.sort(key = myFunc)
print(thislist)

list1 = ['a', 'b', 'c']
list2 = [1, 2, 3]
for x in list2 : 
    list1.append(x)
print (list1)


fruits = ("banana", "apple", "mango", "kiwi" , "pineapple" ,"apple", "banana")
print(type(fruits))


x = ("apple", "kiwi", "banana", "guava")
y = list(x)
y[1] = "sugarcan"
x = tuple(y)
print(x)


thistuple = ("mango" , "banana" , "kiwi")
y = ("orange", )
thistuple +=y
print(thistuple)

fruits = ("mango" , "banana" , "kiwi")
(green , yellow, red) = fruits

print(green)
print(yellow)
print(red)

fruits = ("mango" , "banana" , "kiwi")
i = 0
while i < len(fruits):
    print(fruits[i])
    i = i+1

fruits = ("mango" , "banana" , "kiwi")
for i in range(len(fruits)):
    print(fruits[i])


fruits = {"Mango", "Banana", "Apple"}
print(fruits)

#Duplicate are not allowed
fruits = {"Mango", "Banana", "Apple", "Apple"}
print(fruits)


thisdict = {
    "brand" : "iphone",
    "Model" : 11,
    "Year"  : 2011
}

print(thisdict)


car = {
   "brand" : "ford",
   "model" : "mustang",
   "year"  : "1996"
}

car["color"] = "red"
print(car)

car["year"] = "2022"
print(car)

x = car.items()
print(x)


thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
if "model" in thisdict :
    print("Yes the model is one of the keys in the dictionary")


thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict["year"] = 2018
thisdict.update({"year" : 1964})

thisdict["color"] = "red"
print(thisdict)

thisdict.pop("model")
print(thisdict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
del thisdict["model"]
print(thisdict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.clear()
print(thisdict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
for x in thisdict:
    print(x)

for x in thisdict:
  print(thisdict[x])


c = "geeksforgeeks"

x = tuple(c)
print(x)

y = set(c)
print(y)

b = list(c)
print(b)

char = chr(76)
print(char)

char1 = chr(77)
print(char1)



# while loop 
i = 1
while i < 6 :
    print(i)
    i += 1

i = 1
while i < 6:
    print(i)
    if i== 3:
        break
    i += 1

i = 1
while i < 6:
    i += 1
    if i == 3:
        continue
    print(i)

# double for loop
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]
for x in adj:
    for y in fruits:
        print(x, y)

#if you for some reason have a for loop with no content
for x in [0, 1, 2]:
    pass


#for creating a function
def my_function():
    print("I am a begginer learning python")

my_function()

def new_function(fname):
    print(fname + " " + "refresh")

new_function("Soumya")


def my_function(food):
    for x in food:
        print (x)

fruits = ["apple", "banana", "cherry"]
my_function(fruits)

#lambda function
x = lambda a : a + 10
print(x(5))

def my_function(n):
    return lambda a: a * n

myans = my_function(2)
print(myans(11))

#Array
cars = ["Ford", "Volvo", "BMW"]
x = len(cars)
print(x)

for x in cars:
    print(x)

cars.append("Honda")
cars.pop(1)

#object and class
class MyClass:
    x = 5
p1 = MyClass()
print(p1.x)

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
p1 = Person("Soumya",36)
print(p1.name)
print(p1.age)

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("Motu", 36)


#Inheritance
class Person:
    def __init__(self, fname, lname):
       self.fname = fname
       self.lname = lname
    
    def printname(self):
        print(self.fname, self.lname)

class Student(Person):
    def __init__(self,fname,lname):
        Person.__init__(self,fname, lname)

x = Student("Soumya Kanta", "Sahoo")
x.printname()


class Person:
    def __init__(self,fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)

class Student(Person):
    def __init__(self,fname, lname):
       super().__init__(fname, lname) 

x = Student("Mike" , "Olsen")
x.printname()

class Person:
    def __init__(self,fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)

class Student(Person):
    def __init__(self,fname, lname):
       super().__init__(fname, lname) 
       self.graduationyear = 2019
x = Student("Mike" , "Olsen")
print(x.graduationyear)

class Person:
    def __init__(self,fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)

class Student(Person):
    def __init__(self,fname, lname,year):
       super().__init__(fname, lname) 
       self.graduationyear = year
    def welcome(self):
       print("Welcome", self.firstname, self.lastname, "to the class of", self.graduationyear)   
x = Student("Mike" , "Olsen", 2024)
x.welcome()


#Polymorphism
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def move(self):
        print("Move!")
class Car(Vehicle):
    pass
class Boat(Vehicle):
    def move(self):
        print("Sail!")
class Plane(Vehicle):
    def move(self):
        print("Fly!")

car1 = Car("Ford", "Mustang")
boat1 = Boat("Ibiza", "Touring 20")
plane1 = Plane("Boeing", "747")

for x in (car1, boat1, plane1):
    print(x.brand)
    print(x.model)
    x.move()


#Scope in Python
def myFunc():
    x = 300
    def myInnerFunc():
        print(x)
    myInnerFunc()
myFunc()

x = 300
def myfunc():
    print(x)
myfunc()
print(x)

x = 300
def myfunc():
    x = 200
    print(x)
myfunc()
print(x)

def myfunc():
    global x
    x = 300
myfunc()
print(x)

def myfunc1():
    x = "Jane"
    def myfunc2():
        nonlocal x
        x = "hello"
    myfunc2()
    return x 
print(myfunc1())

#Modules in python
import Questions.module as mx
a = mx.person1["age"]
print(a)

import platform
x = platform.system()
print(x)

import platform
x = dir(platform)
print(x)

from Questions.module import person1
print(person1["name"])

#datetime
import datetime
x = datetime.datetime.now()
print(x)
print(x.year)
print(x.strftime("%A"))

#Math Function in python
x = min(5, 10, 15)
y = max(10, 20, 30)
print(x)
print(y)

x = abs(-7.25)
print(x)

x = pow(4, 3)
print(x)

import math
x = math.sqrt(64)
print(x)

x = math.ceil(1.4)
y = math.floor(1.4)

print(x)
print(y)


#json in python
import json
x = '{"name" : "john", "age" : 30, "city" : "New York"}'

y = json.loads(x)
print(y["age"])

x = {
   "name" : "john",
   "age"  : 30,
   "city" : "USA"
}

y = json.dumps(x)
print(y)

import json

print(json.dumps({"name": "John", "age": 30}))
print(json.dumps(["apple", "bananas"]))
print(json.dumps(("apple", "bananas")))
print(json.dumps("hello"))
print(json.dumps(42))
print(json.dumps(31.76))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))

import json

x = {
  "name": "John",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}

print(json.dumps(x, indent=4, sort_keys=True)) 


#try catch block in python
try:
    print(x)
except:
    print("An exception occurred")

try:
    print(x)
except NameError:
    print("Variable x is not defined")
except:
    print("Something else went wrong")

try:
    print(x)
except:
    print("Something went wrong")
finally:
    print("The try except finished")


try:
    f = open("coverletter.text")
    try:
        f.write("Lorum Ipsum")
    except:
        print("Something went wrong")
    finally:
        f.close()
except:
    print("Something went wrong two")

x = " hello"

if not type(x) is int:
    raise TypeError("Only integers are allowed to type")
