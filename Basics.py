"""
PYTHON FUNDAMENTALS
===================

A beginner-friendly reference covering:
1. print(), variables, data types and type()
2. Characters, ASCII/Unicode and strings
3. String indexing and slicing
4. Type conversion and truthy/falsy values
5. Formatted strings and output
6. User input
7. Operators
8. Conditional statements
9. for loops, range(), break, continue and loop-else

How to use this file:
- Read one section at a time.
- Run the examples in VS Code.
- Interactive examples are placed in functions so the file can be run
  without immediately asking for input.
"""


# ============================================================
# 1. OUTPUT, VARIABLES AND BASIC DATA TYPES
# ============================================================

print("I am learning Python")

# A variable is a name that refers to a value.
name = "Khushi"
age = 26
height = 5.4
is_learning = True

print(name)
print(age)

# type() returns the data type of a value.
print(type(name))        # <class 'str'>
print(type(age))         # <class 'int'>
print(type(height))      # <class 'float'>
print(type(is_learning)) # <class 'bool'>

# Common built-in data types:
# int   -> whole numbers, e.g. 10, -5
# float -> decimal numbers, e.g. 3.14
# str   -> text, e.g. "Python"
# bool  -> True or False
# NoneType -> absence of a value, represented by None


# ============================================================
# 2. CHARACTERS, ord() AND chr()
# ============================================================

character = "A"
code_point = 65

print(ord(character))  # 65: returns the Unicode code point of a character
print(chr(code_point)) # A: returns the character for a Unicode code point

# ord() and chr() work with Unicode, not only ASCII.
print(ord("₹"))
print(chr(9731))       # ☃


# ============================================================
# 3. STRINGS, INDEXING AND SLICING
# ============================================================

# Strings are sequences of characters.
# Strings are immutable: individual characters cannot be changed in place.

name = "Khushi Babbar"

# Positive indexing starts at 0.
print(name[0])   # K
print(name[1])   # h

# Negative indexing starts from the end.
print(name[-1])  # r
print(name[-2])  # a

# Index positions:
# K  h  u  s  h  i     B  a  b  b  a  r
# 0  1  2  3  4  5  6  7  8  9 10 11 12
# -13............... -7 -6 -5 -4 -3 -2 -1

# Slicing syntax: string[start:stop:step]
# start is inclusive; stop is exclusive; step defaults to 1.

print(name[0:5])    # Khush
print(name[6:12])   # Babbar
print(name[:5])     # Khush: start defaults to 0
print(name[6:])     # Babbar: stop defaults to the end
print(name[:])      # Entire string
print(name[0:12:2]) # Every second character in this slice
print(name[::2])    # Every second character across the whole string
print(name[::-1])   # Reverse the string
print(name[::])     # Entire string using default start, stop and step

# Spaces also occupy positions in a string.
# Invalid indexes raise IndexError.
# Slices that extend beyond the string length are safely clipped.

# Useful string operations and methods
message = "  Learn Python Programming  "

print(len(message))                 # Number of characters, including spaces
print(message.strip())              # Remove leading/trailing whitespace
print(message.lower())              # Lowercase
print(message.upper())              # Uppercase
print(message.title())              # Title case
print(message.replace("Python", "C#"))
print(message.split())              # Split into a list of words
print("Python" in message)          # Membership test


# ============================================================
# 4. TYPE CONVERSION
# ============================================================

# Explicit conversion: the programmer converts a value.
number = 12

number_as_string = str(number)
print(number_as_string)
print(type(number_as_string))  # <class 'str'>

decimal_number = float("12.5")
whole_number = int("12")
is_valid = bool(1)

print(decimal_number, whole_number, is_valid)

# Common conversion functions:
# int(), float(), str(), bool(), list(), tuple(), set()

# int("12.5") raises ValueError because "12.5" is not an integer string.
# Use int(float("12.5")) only when truncating the decimal part is intended.

# Implicit conversion: Python performs a compatible conversion automatically.
a = 5
b = 2.5
result = a + b

print(result)        # 7.5
print(type(result))  # <class 'float'>
# In this expression, the integer is promoted to a float.


# ============================================================
# 5. TRUTHY AND FALSY VALUES
# ============================================================

# bool(value) converts a value to True or False.

print(bool(10))       # True
print(bool(-1))       # True
print(bool(0))        # False
print(bool(""))       # False
print(bool("Python")) # True

# Common falsy values:
# False, None, numeric zero (0, 0.0, 0j),
# empty strings and empty collections (e.g. "", [], (), {}, set()),
# and range(0).
#
# Most other values are truthy.
# Note: 0 is falsy, but the string "0" is truthy.


# ============================================================
# 6. FORMATTED STRINGS AND STRING FORMATTING
# ============================================================

name = "Khushi"
age = 26

# f-string: recommended for most modern Python code.
print(f"My name is {name} and I am {age} years old.")

# str.format()
print("My name is {} and I am {} years old.".format(name, age))
print("My name is {0} and I am {1} years old.".format(name, age))

# Older %-formatting.
print("My name is %s and I am %d years old." % (name, age))

# Concatenation: convert non-string values before joining.
print("My name is " + name + " and I am " + str(age) + " years old.")

# Formatting numbers in f-strings.
price = 1234.5678
print(f"Price: {price:.2f}")  # 2 digits after the decimal point


# ============================================================
# 7. INPUT AND OUTPUT
# ============================================================

def input_output_demo():
    """Demonstrate input(); input() always returns a string."""
    user_name = input("What is your name? ")
    age_text = input("What is your age? ")

    age_value = int(age_text)  # Convert the input string to an integer.

    print(f"Hello, {user_name}!")
    print(f"You are {age_value} years old.")


# To run the interactive example, uncomment:
# input_output_demo()

# If a user enters something that cannot be converted to int,
# int() raises ValueError. Exception handling can handle that case.


# ============================================================
# 8. OPERATORS
# ============================================================

# 8.1 Arithmetic operators
a = 10
b = 3

print(a + b)   # Addition: 13
print(a - b)   # Subtraction: 7
print(a * b)   # Multiplication: 30
print(a / b)   # Division: 3.333...
print(a // b)  # Floor division: 3
print(a % b)   # Modulus/remainder: 1
print(a ** b)  # Exponentiation: 1000

# / always performs true division and returns a float.
# // rounds the quotient down towards negative infinity.
print(-10 // 3) # -4
print(-10 % 3)  # 2

# 8.2 Assignment and compound assignment operators
value = 10
value += 5   # value = value + 5
print(value) # 15

value -= 2
value *= 3
value /= 2
value //= 2
value %= 3
value **= 2
print(value)

# 8.3 Comparison operators
x = 10
y = 5

print(x == y)  # Equal to
print(x != y)  # Not equal to
print(x > y)   # Greater than
print(x < y)   # Less than
print(x >= y)  # Greater than or equal to
print(x <= y)  # Less than or equal to

# Comparisons return a Boolean: True or False.

# Strings are compared lexicographically using Unicode code points.
first = "Khushi"
second = "Babbar"

print(first == second)
print(first != second)
print(first > second)
print(first < second)

# String comparison is case-sensitive.
print("apple" < "banana")  # True

# Comparing unrelated types such as a string and an integer with <
# raises TypeError in Python 3.
# print("A" > 34)  # Do not run: TypeError

# 8.4 Logical operators
condition_a = True
condition_b = False

print(condition_a and condition_b) # True only if both are true
print(condition_a or condition_b)  # True if at least one is true
print(not condition_a)              # Reverses the Boolean value

# Logical operators can combine conditions.
a = 2
b = 8

if a > 5 and b < 10:
    print("Condition is True")
else:
    print("Condition is False")

# Other useful operator groups:
# Membership: in, not in
# Identity: is, is not
print("Py" in "Python")  # True


# ============================================================
# 9. CONDITIONAL STATEMENTS: if, elif, else
# ============================================================

number = 7

if number > 5:
    print("Number is greater than 5")
elif number == 5:
    print("Number is equal to 5")
else:
    print("Number is less than 5")

# Python uses indentation to define code blocks.
# The conditions are checked from top to bottom.
# The first matching branch runs; the remaining branches are skipped.

# Example: grade classification
marks = 82

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "Needs improvement"

print(f"Grade: {grade}")


# ============================================================
# 10. LOOPS IN PYTHON
# ============================================================

# The two main loop statements are:
# for   -> iterates over items in an iterable (such as range, string, list)
# while -> repeats while a condition remains True

# A for loop is not limited to a fixed number of repetitions;
# it can iterate over any iterable.


# ============================================================
# 11. range() FUNCTION
# ============================================================

# Syntax: range(start, stop, step)
# start is inclusive; stop is exclusive.
# start defaults to 0 and step defaults to 1.

numbers = range(1, 10, 2)
print(numbers)       # range(1, 10, 2)
print(list(numbers)) # [1, 3, 5, 7, 9]

print(list(range(5)))       # [0, 1, 2, 3, 4]
print(list(range(2, 6)))    # [2, 3, 4, 5]
print(list(range(5, 0, -1)))# [5, 4, 3, 2, 1]

# The step cannot be zero.


# ============================================================
# 12. for LOOPS
# ============================================================

# Print numbers from 0 to 4.
for i in range(5):
    print(i)

# Count down from 5 to 1.
for i in range(5, 0, -1):
    print(i)

# Multiples of 5 from 5 to 50.
for i in range(5, 51, 5):
    print(i)


def print_multiplication_table():
    """Read a number and print its multiplication table."""
    number = int(input("Enter a number to print its table: "))

    for multiplier in range(1, 11):
        print(f"{number} x {multiplier} = {number * multiplier}")


# To run the interactive example, uncomment:
# print_multiplication_table()


# ============================================================
# 13. ITERATING OVER STRINGS
# ============================================================

name = "Khushi"

# Method 1: iterate using indexes.
for index in range(len(name)):
    print(name[index])

# Method 2: iterate directly over the string.
for character in name:
    print(character)

# Method 2 is usually simpler when the index is not needed.

# If both index and character are needed, use enumerate().
for index, character in enumerate(name):
    print(index, character)


# ============================================================
# 14. break AND continue
# ============================================================

# break exits the nearest enclosing loop immediately.
for number in range(1, 6):
    if number == 4:
        break
    print(number)  # 1, 2, 3

# continue skips the rest of the current iteration.
for number in range(1, 6):
    if number == 3:
        continue
    print(number)  # 1, 2, 4, 5


# ============================================================
# 15. else WITH LOOPS
# ============================================================

# A loop's else block runs if the loop finishes normally.
# If the loop exits because of break, its else block does not run.

for number in range(1, 5):
    print(number)
else:
    print("Loop completed without break")

# Example: search for a value.
values = [10, 20, 30, 40]
target = 30

for value in values:
    if value == target:
        print("Value found")
        break
else:
    print("Value not found")

# Important:
# - break: exits the loop; loop-else is skipped.
# - continue: skips only the current iteration; the loop continues.
# - normal completion: loop-else executes.


# ============================================================
# 16. QUICK REVISION
# ============================================================

# print()       -> displays output
# input()       -> reads input as a string
# type()        -> returns the type of a value
# len()         -> returns the length of a sequence
# ord()         -> character to Unicode code point
# chr()         -> Unicode code point to character
# int()/float() -> numeric conversion
# str()/bool()  -> string/Boolean conversion
# range()       -> generates a sequence of integers
# if/elif/else  -> conditional execution
# for           -> iterates over an iterable
# while         -> repeats while a condition is True
# break         -> exits the nearest loop
# continue      -> skips the current iteration
# enumerate()   -> iterates with both index and item


# ============================================================
# 17. PRACTICE QUESTIONS
# ============================================================

# 1. Take a user's name and age, then print them using an f-string.
# 2. Take two numbers and print their sum, difference, product and quotient.
# 3. Convert a temperature from Celsius to Fahrenheit.
# 4. Take a number and check whether it is even or odd.
# 5. Find the largest of three numbers using if-elif-else.
# 6. Check whether a year is a leap year.
# 7. Print numbers from 1 to 100 using a for loop.
# 8. Print all even numbers between 1 and 50.
# 9. Print the multiplication table of a number.
# 10. Find the sum of the first n natural numbers.
# 11. Count the vowels in a string.
# 12. Reverse a string using slicing.
# 13. Check whether a string is a palindrome.
# 14. Find the factorial of a number using a loop.
# 15. Print numbers from 1 to 100, skipping multiples of 5.
# 16. Search for a number in a list using a loop and loop-else.
