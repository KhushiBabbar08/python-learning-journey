# ===========================================================================
# TOPIC: ABSTRACTION (Abstract Base Classes, module: abc)
# ===========================================================================
# BRIEF:
#   - Abstraction = show WHAT an object can do, hide HOW it does it.
#   - Python has no "abstract" keyword. Use the built-in `abc` module:
#       ABC             -> base class; makes a class abstract
#       @abstractmethod -> a method every subclass MUST implement
#   - An abstract class CANNOT be instantiated (raises TypeError).
#   - A subclass that implements all abstract methods CAN be instantiated.
#
# EXAMPLE (below): Animal is the abstract blueprint; Dog and Cat implement make_sound().
# ===========================================================================

#Abstraction does not exist in python, but we can achieve it using a library called abc (Abstract Base Class). 
#It is a module that provides the infrastructure for defining abstract base classes in Python.
#An abstract base class is a class that cannot be instantiated, and it is meant to be subclassed. 
# It can contain abstract methods, which are methods that have no implementation and must be implemented by subclasses.

from abc import ABC, abstractmethod 

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal): #Inherited the abstract class Animal and implemented the abstract method make_sound
    def make_sound(self):
        return "Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"

#Abstract Classes are classes that contains one or more abstract methods.
#Abstract methods are methods that are declared, but contain no implementation.
#
#Example usage (uncomment to try):
#   print(Dog().make_sound())   -> Woof!
#   print(Cat().make_sound())   -> Meow!
#   Animal()                    -> TypeError: can't instantiate abstract class
