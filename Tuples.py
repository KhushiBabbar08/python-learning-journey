
# ============================================================
# PYTHON TUPLES
# ============================================================

# A tuple is a built-in Python data structure used to store
# multiple elements in a single variable.
#
# Tuples are:
#
# 1. Ordered       - The insertion order is maintained.
# 2. Immutable    - Elements cannot be changed after creation.
# 3. Allow duplicates - Duplicate values are permitted.
# 4. Heterogeneous - Can contain different data types.
# 5. Indexed      - Elements can be accessed using indexes.
#
# Tuples are useful when we want to store data that should
# not be modified after creation.


# ============================================================
# 1. CREATING A TUPLE
# ============================================================

# Tuples are generally created using parentheses ().

a = (1, 2, 3, 4, 5)

print(a)

# Output:
# (1, 2, 3, 4, 5)


# Tuple containing different data types.

a = (1, 2, 5, 5, True, False, "Python", 6.5)

print(a)


# Duplicate values are allowed.

a = (1, 2, 2, 3, 3, 3)

print(a)

# Output:
# (1, 2, 2, 3, 3, 3)


# ============================================================
# 2. SINGLE ELEMENT TUPLE
# ============================================================

# IMPORTANT:
# Parentheses alone do not create a tuple.
# A comma is required for a single-element tuple.

m = (1)

print(type(m))

# Output:
# <class 'int'>


# Correct way to create a single-element tuple.

m = (1,)

print(type(m))

# Output:
# <class 'tuple'>


# Empty tuple.

m = ()

print(type(m))

# Output:
# <class 'tuple'>


# ============================================================
# 3. ACCESSING TUPLE ELEMENTS (INDEXING)
# ============================================================

# Tuples are ordered and support indexing.
#
# Positive indexing starts from 0.
# Negative indexing starts from -1.

a = (10, 20, 30, 40, 50)

print(a[0])   # First element: 10
print(a[1])   # Second element: 20
print(a[-1])  # Last element: 50
print(a[-2])  # Second last element: 40


# ============================================================
# 4. TUPLE SLICING
# ============================================================

# Syntax:
# tuple[start:stop:step]
#
# Start: Starting index (included)
# Stop: Ending index (excluded)
# Step: Number of positions to skip.

a = (10, 20, 30, 40, 50, 60)

print(a[0:3])   # (10, 20, 30)
print(a[1:4])   # (20, 30, 40)
print(a[:3])    # (10, 20, 30)
print(a[2:])    # (30, 40, 50, 60)
print(a[::2])   # (10, 30, 50)
print(a[::-1])  # (60, 50, 40, 30, 20, 10)


# ============================================================
# 5. TRAVERSING A TUPLE
# ============================================================

# Traversing means accessing each element one by one.
# Traversing a tuple is similar to traversing a list.

a = (10, 20, 30, 40, 50)


# Method 1: Using range() and len()

for i in range(len(a)):
    print(a[i])


# Method 2: Using a for loop directly.

for i in a:
    print(i)


# Method 3: Using enumerate()

for index, value in enumerate(a):
    print("Index:", index, "Value:", value)


# ============================================================
# 6. TUPLE METHODS
# ============================================================

# Tuples have two built-in methods:
#
# 1. index()
# 2. count()


# ------------------------------------------------------------
# 6.1 index()
# ------------------------------------------------------------

# Returns the index of the first occurrence of an element.

a = (1, 2, 5, 5, 5, 6)

print(a.index(5))

# Output:
# 2

# index() can also accept start and stop positions.

print(a.index(5, 3))

# Output:
# 3


# ------------------------------------------------------------
# 6.2 count()
# ------------------------------------------------------------

# Returns the number of occurrences of an element.

a = (1, 2, 5, 5, 5, 6)

print(a.count(5))

# Output:
# 3


# ============================================================
# 7. TUPLE IMMUTABILITY
# ============================================================

# Tuples are immutable.
# This means we cannot change, add or remove elements
# after creating a tuple.

a = (10, 20, 30)

# a[0] = 100
# TypeError: 'tuple' object does not support item assignment

# a.append(40)
# AttributeError: 'tuple' object has no attribute 'append'

# a.remove(20)
# AttributeError: 'tuple' object has no attribute 'remove'


# ============================================================
# 8. TUPLE UNPACKING
# ============================================================

# Tuple unpacking allows us to assign tuple elements
# to multiple variables in a single statement.

a = (1, 2, 3, 4)

x, y, z, w = a

print(x)
print(y)
print(z)
print(w)

# Output:
# 1
# 2
# 3
# 4


# Number of variables must match the number of elements.

# a, b = (1, 2, 3)
# ValueError: too many values to unpack


# Using * to collect remaining elements.

a, *b = (1, 2, 3, 4, 5)

print(a)
print(b)

# Output:
# 1
# [2, 3, 4, 5]


# Another example.

a, b, *c = (10, 20, 30, 40, 50)

print(a)
print(b)
print(c)

# Output:
# 10
# 20
# [30, 40, 50]


# ============================================================
# 9. TUPLE PACKING
# ============================================================

# Tuple packing means combining multiple values into a tuple.

a = 10, 20, 30

print(a)

print(type(a))

# Output:
# (10, 20, 30)
# <class 'tuple'>


# ============================================================
# 10. CONVERTING LIST INTO TUPLE
# ============================================================

# tuple() converts an iterable into a tuple.

numbers = [10, 20, 30, 40]

result = tuple(numbers)

print(result)

# Output:
# (10, 20, 30, 40)


# ============================================================
# 11. CONVERTING TUPLE INTO LIST
# ============================================================

# list() converts a tuple into a list.
# This is useful when we need to modify tuple data.

a = (10, 20, 30, 40)

result = list(a)

result.append(50)

print(result)

# Output:
# [10, 20, 30, 40, 50]


# ============================================================
# 12. TUPLE CONCATENATION
# ============================================================

# We can combine two tuples using the + operator.

a = (1, 2, 3)
b = (4, 5, 6)

result = a + b

print(result)

# Output:
# (1, 2, 3, 4, 5, 6)


# ============================================================
# 13. TUPLE REPETITION
# ============================================================

# The * operator repeats the elements of a tuple.

a = (1, 2, 3)

result = a * 3

print(result)

# Output:
# (1, 2, 3, 1, 2, 3, 1, 2, 3)


# ============================================================
# 14. CHECKING ELEMENT EXISTENCE
# ============================================================

# Use the 'in' operator to check whether an element exists.

a = (10, 20, 30, 40)

print(20 in a)      # True
print(100 in a)     # False

print(20 not in a)  # False


# ============================================================
# 15. BUILT-IN FUNCTIONS WITH TUPLES
# ============================================================

numbers = (10, 20, 30, 40, 50)

print(len(numbers))  # Number of elements
print(sum(numbers))  # Sum of elements
print(max(numbers))  # Greatest element
print(min(numbers))  # Smallest element

# sorted() returns a LIST, not a tuple.

result = sorted(numbers)

print(result)
print(type(result))

# Output:
# [10, 20, 30, 40, 50]
# <class 'list'>


# ============================================================
# 16. NESTED TUPLES
# ============================================================

# A tuple can contain other tuples.

a = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

print(a)

# Access the first nested tuple.

print(a[0])

# Access an individual element.

print(a[1][2])

# Output:
# 6


# ============================================================
# 17. TUPLES INSIDE LISTS AND LISTS INSIDE TUPLES
# ============================================================

# A tuple can contain a list.

a = (1, 2, [3, 4])

print(a)

# The list inside the tuple is mutable.

a[2].append(5)

print(a)

# Output:
# (1, 2, [3, 4, 5])

# Important:
# The tuple itself is still immutable.
# However, a mutable object stored inside it can be modified.


# A list can also contain tuples.

students = [
    ("Ananya", 25),
    ("Rahul", 26),
    ("Priya", 24)
]

for name, age in students:
    print("Name:", name, "Age:", age)


# ============================================================
# 18. WHY USE TUPLES?
# ============================================================

# 1. When data should not be reassigned or modified.
# 2. To group related values together.
# 3. To return multiple values from a function.
# 4. To use immutable collections as dictionary keys,
#    provided all their elements are hashable.
# 5. Tuples can be used as elements inside sets,
#    provided all their elements are hashable.


# Example: Returning multiple values from a function.

def calculate(a, b):
    return a + b, a - b

result = calculate(10, 5)

print(result)

# Output:
# (15, 5)


# ============================================================
# 19. LIST VS TUPLE
# ============================================================

# List:
# 1. Created using []
# 2. Mutable
# 3. Allows duplicates
# 4. Supports indexing
# 5. Has many modification methods
#
# Tuple:
# 1. Created using ()
# 2. Immutable
# 3. Allows duplicates
# 4. Supports indexing
# 5. Has only two tuple-specific methods:
#    index() and count()


# ============================================================
# 20. IMPORTANT POINTS TO REMEMBER
# ============================================================

# 1. Tuples are ordered.
# 2. Tuples are immutable.
# 3. Duplicate elements are allowed.
# 4. Tuples can contain different data types.
# 5. Indexing starts from 0.
# 6. Negative indexing starts from -1.
# 7. Tuples support slicing.
# 8. Tuples can be traversed using loops.
# 9. Tuples have two methods: index() and count().
# 10. A single-element tuple requires a trailing comma.
# 11. Empty parentheses create an empty tuple.
# 12. Tuple unpacking assigns elements to variables.
# 13. Tuple packing combines values into a tuple.
# 14. Tuples can contain nested lists and tuples.
# 15. Mutable objects inside tuples can still be modified.


# ============================================================
# 21. PRACTICE QUESTIONS
# ============================================================

# Beginner Level:
#
# 1. Create a tuple containing five numbers.
# 2. Access the first and last elements of a tuple.
# 3. Find the length of a tuple.
# 4. Count how many times a particular element occurs.
# 5. Find the index of a particular element.
# 6. Reverse a tuple using slicing.
#
# Intermediate Level:
#
# 7. Convert a list into a tuple.
# 8. Convert a tuple into a list and add a new element.
# 9. Unpack a tuple into multiple variables.
# 10. Find the maximum and minimum elements.
# 11. Combine two tuples.
# 12. Find common elements between two tuples.
# 13. Remove duplicate elements from a tuple.
#
# Advanced Level:
#
# 14. Sort a tuple of numbers.
# 15. Find the second largest element in a tuple.
# 16. Create a nested tuple and access a specific element.
# 17. Given a tuple of student records, find the student
#     with the highest marks.
# 18. Return multiple values from a function using a tuple.


# ============================================================
# END OF TUPLE NOTES
# ============================================================
