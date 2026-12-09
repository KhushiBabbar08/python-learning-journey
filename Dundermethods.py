# ===========================================================================
# TOPIC: DUNDER (MAGIC) METHODS
# ===========================================================================
# BRIEF:
#   - Special methods named __something__ (double underscore before and after).
#   - Python calls them automatically when you use an operator or built-in:
#       __init__ -> Animal("Dog")        (constructor, runs on creation)
#       __str__  -> print(obj)           (readable text for the object)
#       __len__  -> len(obj)             (length of the object)
#       __add__  -> obj + other          (the + operator)
#   - They let your own classes behave like built-in types (operator overloading).
#
# EXAMPLE (below): Animal("Dog") + Animal("Cat") -> "DogCat"
# ===========================================================================

#Dunder Methods are the special method in python
#Start and End with double underscore(__)

#They automatically get called when we perform certain operations on the object of a class.

class Animal:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Animal Name: {self.name}"

    def __len__(self):
        return len(self.name)

    def __add__(self, other): #other is the another object of the same class, which is passed as an argument to the __add__ method.
        return self.name + other.name

obj = Animal("Dog")
print(obj) #This will call the __str__ method of the Animal class
print(len(obj)) #This will call the __len__ method of the Animal class
print(obj + Animal("Cat")) #This will call the __add__ method of the Animal class, and pass the object of the Animal class as an argument to the __add__ method.

