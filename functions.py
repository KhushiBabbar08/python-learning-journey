
# ============================================================
# PYTHON FUNCTIONS
# ============================================================

# A function is a block of reusable code designed to perform
# a specific task.
#
# Functions help us:
# 1. Avoid code duplication.
# 2. Improve code readability.
# 3. Divide a large program into smaller parts.
# 4. Reuse code whenever required.


# ============================================================
# 1. DEFINING AND CALLING A FUNCTION
# ============================================================

# To define a function in Python, we use the 'def' keyword,
# followed by the function name and parentheses.
#
# The function body starts with a colon (:) and must be indented.

def Myfunction():
    print("Hello World")


# Calling the function
Myfunction()

# Output:
# Hello World


# ============================================================
# 2. FUNCTION PARAMETERS AND ARGUMENTS
# ============================================================

# Parameters:
# Variables defined inside the function definition.
#
# Arguments:
# Actual values passed to the function when calling it.

def calculateAge(currentyear, birthyear):
    age = currentyear - birthyear
    print("Your age is:", age)


# currentyear and birthyear are parameters.
# 2026 and 2000 are arguments.

calculateAge(2026, 2000)

# Output:
# Your age is: 26


# ============================================================
# 3. TYPES OF ARGUMENTS IN PYTHON
# ============================================================

# Python supports different ways of passing arguments:
#
# 1. Positional arguments
# 2. Keyword arguments
# 3. Default arguments
# 4. Variable-length arguments (*args and **kwargs)


# ------------------------------------------------------------
# 3.1 POSITIONAL ARGUMENTS
# ------------------------------------------------------------

# The order of arguments matters.
# Values are assigned to parameters based on their position.

def calculateAge(currentyear, birthyear):
    age = currentyear - birthyear
    print("Your age is:", age)


calculateAge(2026, 2000)

# Output:
# Your age is: 26

# Changing the order changes the result.
calculateAge(2000, 2026)

# Output:
# Your age is: -26


# ------------------------------------------------------------
# 3.2 KEYWORD ARGUMENTS
# ------------------------------------------------------------

# Arguments are passed using parameter names.
# The order of arguments does not matter when using keywords.

def calculateAge(currentyear, birthyear):
    age = currentyear - birthyear
    print("Your age is:", age)


calculateAge(birthyear=2000, currentyear=2026)

# Output:
# Your age is: 26


# ------------------------------------------------------------
# 3.3 DEFAULT ARGUMENTS
# ------------------------------------------------------------

# A default argument is a parameter that already has a value.
# If the caller does not provide a value, the default is used.

def calculateAge(currentyear, birthyear=2000):
    age = currentyear - birthyear
    print("Your age is:", age)


calculateAge(2026)

# Output:
# Your age is: 26

# Overriding the default value
calculateAge(2026, 1998)

# Output:
# Your age is: 28


# Important:
# Parameters with default values should come after
# parameters without default values.

# Correct:
def greet(name, message="Hello"):
    print(message, name)

greet("Ananya")
greet("Ananya", "Welcome")


# ============================================================
# 4. RETURN STATEMENT
# ============================================================

# The return statement:
# 1. Exits the function.
# 2. Sends a result back to the caller.
#
# Unlike print(), return allows us to store and reuse the result.

def calculateAge(currentyear, birthyear):
    age = currentyear - birthyear
    return age


result = calculateAge(2026, 2000)

print("Your age is:", result)

# Output:
# Your age is: 26


# Difference between print() and return:

def add1(a, b):
    print(a + b)


def add2(a, b):
    return a + b


result1 = add1(10, 20)
result2 = add2(10, 20)

print(result1)  # None
print(result2)  # 30

# print() displays a value.
# return sends a value back from the function.
# A function without an explicit return statement returns None.


# ============================================================
# 5. FUNCTION WITH MULTIPLE RETURN VALUES
# ============================================================

# Python allows a function to return multiple values.
# They are returned together as a tuple.

def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication


result = calculate(10, 5)

print(result)

# Output:
# (15, 5, 50)

# We can also unpack the returned values.

add, sub, mul = calculate(10, 5)

print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)


# ============================================================
# 6. VARIABLE-LENGTH ARGUMENTS (*args)
# ============================================================

# *args allows a function to accept any number of positional
# arguments.
#
# The arguments are collected into a tuple.

def addNumbers(*args):
    total = 0

    for number in args:
        total += number

    return total


print(addNumbers(10, 20))
print(addNumbers(10, 20, 30))
print(addNumbers(10, 20, 30, 40))

# Output:
# 30
# 60
# 100


# ============================================================
# 7. VARIABLE-LENGTH KEYWORD ARGUMENTS (**kwargs)
# ============================================================

# **kwargs allows a function to accept any number of keyword
# arguments.
#
# The arguments are collected into a dictionary.

def displayDetails(**kwargs):

    for key, value in kwargs.items():
        print(key, ":", value)


displayDetails(name="Ananya", age=25, city="Mumbai")

# Output:
# name : Ananya
# age : 25
# city : Mumbai


# ============================================================
# 8. COMBINING ARGUMENT TYPES
# ============================================================

# A function can combine positional, default, *args and **kwargs.
#
# General order:
# regular parameters, *args, keyword-only parameters, **kwargs

def example(name, *args, city="Mumbai", **kwargs):
    print("Name:", name)
    print("Args:", args)
    print("City:", city)
    print("Kwargs:", kwargs)


example(
    "Ananya",
    10,
    20,
    city="Delhi",
    age=25,
    role="Developer"
)

# Output:
# Name: Ananya
# Args: (10, 20)
# City: Delhi
# Kwargs: {'age': 25, 'role': 'Developer'}


# ============================================================
# 9. LOCAL AND GLOBAL VARIABLES
# ============================================================

# Local variable:
# A variable created inside a function.
# It can normally be accessed only inside that function.

def myFunction():
    message = "Hello Python"
    print(message)


myFunction()

# print(message)  # NameError: message is not defined


# Global variable:
# A variable created outside a function.
# It can be accessed inside functions.

message = "Hello World"


def displayMessage():
    print(message)


displayMessage()


# Using the global keyword:
# The global keyword allows us to modify a global variable
# from inside a function.

count = 10


def updateCount():
    global count
    count = 20


updateCount()

print(count)

# Output:
# 20


# ============================================================
# 10. LAMBDA FUNCTIONS
# ============================================================

# A lambda function is a small anonymous function.
# It can contain only one expression.
#
# Syntax:
# lambda arguments: expression

square = lambda x: x * x

print(square(5))

# Output:
# 25


add = lambda a, b: a + b

print(add(10, 20))

# Output:
# 30


# ============================================================
# 11. RECURSIVE FUNCTIONS
# ============================================================

# A recursive function is a function that calls itself.
#
# Every recursive function should have a base condition
# to stop the recursive calls.

def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


print(factorial(5))

# Output:
# 120

# Explanation:
# factorial(5) = 5 * 4 * 3 * 2 * 1 = 120


# ============================================================
# 12. DOCSTRINGS
# ============================================================

# A docstring describes what a function does.
# It is written using triple quotes immediately after
# the function definition.

def calculateSum(a, b):
    """
    This function accepts two numbers
    and returns their sum.
    """
    return a + b


print(calculateSum(10, 20))

# Access the function documentation
print(calculateSum.__doc__)


# ============================================================
# 13. TYPE HINTS
# ============================================================

# Type hints indicate the expected types of parameters
# and the return value.
#
# Python does not enforce these types at runtime by default.

def multiply(a: int, b: int) -> int:
    return a * b


result = multiply(10, 5)

print(result)

# Output:
# 50


# ============================================================
# 14. IMPORTANT POINTS TO REMEMBER
# ============================================================

# 1. Use def to define a function.
# 2. Function names should follow snake_case convention.
# 3. Parameters are defined in the function definition.
# 4. Arguments are passed when calling a function.
# 5. Positional arguments depend on order.
# 6. Keyword arguments use parameter names.
# 7. Default arguments provide fallback values.
# 8. *args collects positional arguments into a tuple.
# 9. **kwargs collects keyword arguments into a dictionary.
# 10. return sends a value back to the caller.
# 11. A function without return explicitly returns None.
# 12. Local variables are created inside functions.
# 13. Global variables are created outside functions.
# 14. Recursive functions call themselves.
# 15. Lambda functions are small anonymous functions.


# ============================================================
# 15. PRACTICE QUESTIONS
# ============================================================

# Beginner Level:
#
# 1. Create a function to print "Hello Python".
# 2. Create a function that accepts two numbers and returns
#    their addition.
# 3. Create a function that accepts a number and returns
#    its square.
# 4. Create a function to calculate the area of a rectangle.
# 5. Create a function that checks whether a number is even
#    or odd.
#
# Intermediate Level:
#
# 6. Create a function to calculate factorial of a number.
# 7. Create a function that accepts a list and returns
#    the largest element.
# 8. Create a function that accepts any number of arguments
#    using *args and returns their sum.
# 9. Create a function that accepts employee details using
#    **kwargs and displays them.
# 10. Create a function that checks whether a string
#     is a palindrome.
#
# Advanced Level:
#
# 11. Create a recursive function to calculate factorial.
# 12. Create a recursive function to calculate Fibonacci.
# 13. Create a function that returns multiple values:
#     addition, subtraction, multiplication and division.
# 14. Create a function that accepts a list and returns
#     a new list containing only even numbers.
# 15. Create a function to count the frequency of each
#     element in a list.
