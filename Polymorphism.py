
# ===========================================================================
# TOPIC: POLYMORPHISM ("many forms")
# ===========================================================================
# BRIEF:
#   - Same method call, different behaviour depending on the object.
#   - Ways to get it in Python:
#       1. METHOD OVERRIDING : a child class redefines a parent method (same name)
#       2. DUCK TYPING       : any object with the right method works, no shared parent needed
#       3. OPERATOR OVERLOADING : +, *, etc. behave differently (see DunderMthods.py)
#   - Python does NOT support method/function overloading. Two definitions with the
#     same name in one scope: the LAST one wins.
#
# EXAMPLES (below):
#   Human().show()                    -> Human class   (overrides Animal.show)
#   obj1.show() / obj2.show()         -> same call, different output (duck typing)
# ===========================================================================

def show():
    print("This is show method 1")

def show():
    print("This is show method 2")

show() #This will call the second show method, as it replaces the first one.

#Note: a second def with the same name replaces the first. Only the last one is kept.
#To use both, give them different names (or put them in different classes).

#Polymorphism in Python is achieved mainly through overriding and duck typing (see below).

#In compile-time languages (e.g. Java, C++), there are 3 ways to achieve polymorphism:
#1. Function Overloading: When two or more functions have the same name but different parameters
#2. Operator Overloading: When two or more operators have the same name but different parameters
#3. Method Overloading: When two or more methods have the same name but different parameters

#Python does not support Method Overloading.

class Animal:
    def show(self):
        print("Animal class")

    #def show(self, name):    This will not be allowed in python, as it overwrites the previous show method.
    #    print(f"Animal class: {name}")

class Human(Animal):
    def show(self):
        print("Human class")

obj = Human()
obj.show() #This will call the show method of Human class, as it overrides the show method of Animal class.
#This is called Method Overriding, which is a way to achieve polymorphism in python.

#Duck Typing: In python, we can achieve polymorphism by using duck typing.
# Duck typing is a concept in python where the type of an object is determined by its behavior rather than its class.
#Example: If an object walks like a duck and quacks like a duck, then it is a duck.

class Myclass1:
    def show(self):
        print("Myclass1 class")

class Myclass2:
    def show(self):
        print("Myclass2 class")

obj1 = Myclass1()
obj2 = Myclass2()

obj1.show() #This will call the show method of Myclass1
obj2.show() #This will call the show method of Myclass2
