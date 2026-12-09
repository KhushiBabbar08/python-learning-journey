# ===========================================================================
# TOPIC: INHERITANCE
# ===========================================================================
# BRIEF:
#   - A child (sub) class reuses the attributes and methods of a parent (super) class.
#   - super() calls the parent's constructor or methods from inside the child.
#   - Overriding: the child redefines a parent method with the same name.
#   - Types shown in this file:
#       1. Single     : Child(Parent)
#       2. Multiple   : Robots(Animal, human)
#       3. Multilevel : Child -> Parent -> GrandParent
#
# EXAMPLES (below):
#   Child("Child1", 10).show()  -> Child Name: Child1, Age: 10
#   Robots() gets name1, name2 and name3 from its three classes
# ===========================================================================

# Inheritance is basically a way to create a new class that is based on an existing class. 
# The new class inherits the attributes and methods of the existing class, allowing you to reuse code and create more specialized classes.

class Parent: #Parent class/Super class
    def __init__(self, name):
        self.name = name #instance variable

    def show(self):
        print(f"Parent Name: {self.name}")
        
class Child(Parent): #Child class inherits from Parent class (Child class/Sub class)
    def __init__(self, name, age):
        super().__init__(name) #Calling the constructor of Parent class (To call any method of the parent class, we use the super() function)
        self.age = age

    def show(self): #Overriding the show method of Parent class
        print(f"Child Name: {self.name}, Age: {self.age}")

obj1 = Parent("Parent1")
obj1.show()

obj2 = Child("Child1",10)
obj2.show()

#Type of Inheritance:
# 1. Single Inheritance: A child class inherits from a single parent class.
# 2. Multiple Inheritance: A child class inherits from multiple parent classes.

#Multiple Inheritance

class Animal:
    name1 = "Animal"

class human:
    name2 = "Human"

class Robots(Animal,human):
    name3 = "Robots"

obj3 = Robots()
print(obj3.name1) #Accessing the name1 variable from Animal class
print(obj3.name2) #Accessing the name2 variable from human class
print(obj3.name3) #Accessing the name3 variable from Robots class   

#Attribute and method lookup follows the MRO (Method Resolution Order): parents are searched left to right. 
# Since Animal is listed first, Animal is searched before human. 
# This is MRO (Method Resolution Order) in Python, which determines the order in which classes are searched when looking for a method or attribute.

# If you want to call the constructor function of the second parent class (human), 
# you can do so by explicitly calling it using the super() function.

#Multilevel Inheritance: A child class inherits from a parent class, which in turn inherits from another parent class.

class GrandParent:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"GrandParent Name: {self.name}") 

class Parent(GrandParent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def show(self):
        print(f"Parent Name: {self.name}, Age: {self.age}")

class Child(Parent):
    def __init__(self, name, age, gender):
        super().__init__(name, age)
        self.gender = gender

    def show(self):
        print(f"Child Name: {self.name}, Age: {self.age}, Gender: {self.gender}")

obj4 = Child("Child2", 12, "Male")
obj4.show()
#print(Robots.__mro__)   -> (Robots, Animal, human, object)
