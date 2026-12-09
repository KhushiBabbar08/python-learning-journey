# ===========================================================================
# TOPIC: ENCAPSULATION (access modifiers)
# ===========================================================================
# BRIEF:
#   - Bundle data (variables) and the methods that work on it inside one class.
#   - Hide internal details and protect data from accidental changes.
#   - Access levels in Python (mostly by naming convention):
#       name    -> PUBLIC    : accessible everywhere
#       _name   -> PROTECTED : "internal use" by convention; class and subclasses
#       __name  -> PRIVATE   : name-mangled to _ClassName__name; use inside the class
#
# EXAMPLES (below):
#   BhopalFactory().show()    -> prints 10 (public attribute inherited from Factory)
#   fact.show_private()       -> reads the private __c from inside the class
# ===========================================================================

#Encapsulation means putting data(Variables) and methods that operate on that data within a single unit (class)
#It also means hiding the internal details of how things work, and only showing what is needed.

#It gives control over the data and methods, and prevents accidental modification of data.

#Access Modifiers in Python: Modifiers that manages the access
#1. Public: Accessible from anywhere
#2. Protected: Accessible within the class and its subclasses
#3. Private: Accessible only within the class

#Note: Python does not truly enforce Protected (_x). It is only a naming convention.
#Private (__x) is name-mangled, so it is hard to reach from outside the class.

class Factory:
    a = 10 #Public variable
    _b = 20 #Protected variable

    def show(self):
        print("This is show method") #Public method

class BhopalFactory(Factory):

    def show(self):
        print(super().a) #This will print the value of the public variable a from the parent class

obj = BhopalFactory()
obj.show()   #prints: 10

#Private variables and methods are not accessible from outside the class, but they can be accessed from within the class using the self keyword.
#It is required because someone can not change my attributes and methods from outside the class, which can lead to unexpected behavior.
#Need to add double underscore before the variable or method name to make it private.

class Factory:
    a = 10 #Public variable
    _b = 20 #Protected variable
    __c = 30 #Private variable

    def show(self):
        print("This is show method") #Public method

    def show_private(self):
        print(f"This is a Private method {self.__c}") #Public method that reads the private variable __c

    def __show_private(self):
        print("This is a private method") #Private method

fact = Factory()

#print(fact.__c) #This will raise an AttributeError because the private variable __c is not accessible from outside the class
#fact.__show_private() #This will raise an AttributeError because the private method __show_private is not accessible from outside the class

fact.show_private()   #prints: This is a Private method 30
#Name mangling: __c is stored as _Factory__c, so this also works (but avoid it in real code):
#print(fact._Factory__c)   #prints: 30
