# ===========================================================================
# TOPIC: DECORATORS (plus *args and **kwargs)
# ===========================================================================
# BRIEF:
#   - A decorator is a function that takes a function, adds extra behaviour
#     around it, and returns the new function.
#   - @decorate placed above  def hello():  means:  hello = decorate(hello)
#   - wrapper(*a, **k) accepts ANY positional (*a) and keyword (**k) arguments,
#     so one decorator can wrap functions with different signatures.
#   - *args   -> tuple of extra positional arguments
#   - **kwargs -> dict of extra keyword arguments
#
# EXAMPLES (below):
#   hello()               -> prints "Wrapping above", the body, then "Warpping below"
#   summation(9, 10, 10)  -> decorator adds the numbers and prints the result
#   kwargsfunc(name=...)  -> loops over keyword arguments
# ===========================================================================

def decorate(func):
    def wrapper(*a,**k): #This is important to pass to handle positional or key word arguments 
        print("Wrapping above")
        func(*a,**k)
        print("Warpping below")
    return wrapper

@decorate
def hello(): #Internally it is called as decorate(hello)
    print("I am inside hello function")

#hello()   -> prints: Wrapping above / I am inside hello function / Warpping below

def myfunc(func):
    def wrapper(*a,**k):
        sum = 0;
        print("I am adding the numbers:")
        for i in a:
            sum = i + sum
        func(*a,**k)
        print(f"The result is sum : {sum}")
    return wrapper

@myfunc
def summation(*a):
    print(f"The summation is : ")

#summation(9,10,10)   -> prints the "adding" line, then "The result is sum : 29"

#Keyword arguments: **kw collects named arguments into a dictionary (kw = {'kb': ..., ...})
def kwargsfunc(**kw):
    for i in kw:
        print(f"The key is {i} and the value is {kw[i]}")

kwargsfunc(kb = 'Khushibabbar', mb='Mokshbabbar', io = 56)
    
