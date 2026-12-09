
# ============================================================
# PYTHON SETS
# ============================================================

# A set is a built-in Python data structure used to store
# multiple unique elements.
#
# There are four main built-in collection data structures:
#
# 1. List       - Ordered and mutable
# 2. Tuple      - Ordered and immutable
# 3. Set        - Unordered and mutable
# 4. Dictionary - Key-value pairs
#
# ============================================================
# 1. INTRODUCTION TO SETS
# ============================================================

# Characteristics of Sets:
#
# 1. Mutable:
#    We can add or remove elements after creating a set.
#
# 2. Unique Elements:
#    Sets do not allow duplicate values.
#
# 3. Unordered:
#    Sets do not maintain a guaranteed positional order.
#
# 4. Unindexed:
#    We cannot access elements using index positions.
#
# 5. Heterogeneous:
#    Sets can contain different hashable data types,
#    such as integers, strings and tuples.
#
# 6. Immutable elements:
#    Elements inside a set must be hashable.
#    Lists and dictionaries cannot be stored inside a set.


# ============================================================
# 2. CREATING A SET
# ============================================================

# Sets are generally created using curly braces {}.

s = {1, 2, 3, 4, 5}

print(s)


# Duplicate values are automatically removed.

s = {1, 2, 2, 3, 3, 4}

print(s)

# Output:
# {1, 2, 3, 4}


# IMPORTANT:
# An empty {} creates a dictionary, NOT a set.

a = {}

print(type(a))

# Output:
# <class 'dict'>


# To create an empty set, use set().

s = set()

print(type(s))

# Output:
# <class 'set'>


# ============================================================
# 3. SETS WITH DIFFERENT DATA TYPES
# ============================================================

s = {1, 2, 3, "Python", 4.5, True}

print(s)

# Note:
# True and 1 are considered equal in Python.
# Therefore, they cannot both appear as separate elements
# in the same set.

# Valid:
s = {1, "Python", 4.5, (10, 20)}

print(s)

# Invalid:
# s = {1, 2, [3, 4]}
# TypeError: unhashable type: 'list'

# Invalid:
# s = {1, 2, {"name": "Ananya"}}
# TypeError: unhashable type: 'dict'


# ============================================================
# 4. ACCESSING ELEMENTS IN A SET
# ============================================================

# Sets are unordered and do not support indexing.

s = {10, 20, 30, 40}

# print(s[0])
# TypeError: 'set' object is not subscriptable


# We can traverse a set using a for loop.

for i in s:
    print(i)


# Check whether an element exists in a set.

print(20 in s)      # True
print(100 in s)     # False


# ============================================================
# 5. ADDING ELEMENTS TO A SET
# ============================================================

s = {1, 2, 3}

# add(): Adds one element to the set.

s.add(4)

print(s)

# Output:
# {1, 2, 3, 4}


# Adding an existing element does not create a duplicate.

s.add(2)

print(s)


# update(): Adds multiple elements to a set.

s.update([5, 6, 7])

print(s)

# We can also update using another set.

s.update({8, 9})

print(s)


# ============================================================
# 6. REMOVING ELEMENTS FROM A SET
# ============================================================

s = {1, 2, 3, 4, 5}


# remove():
# Removes the specified element.
# Raises KeyError if the element does not exist.

s.remove(2)

print(s)


# discard():
# Removes the specified element.
# Does not raise an error if the element does not exist.

s.discard(10)

print(s)


# pop():
# Removes and returns an arbitrary element.
# Do not assume it always removes the first element.

removed = s.pop()

print("Removed element:", removed)
print(s)


# clear():
# Removes all elements from the set.

s.clear()

print(s)

# Output:
# set()


# ============================================================
# 7. SET UNION
# ============================================================

# Union combines all unique elements from both sets.
#
# Symbol: |
# Method: union()

a = {1, 2, 3}
b = {2, 3, 4}

union_set = a.union(b)

print(union_set)

# Output:
# {1, 2, 3, 4}


# Another way using the | operator.

us = a | b

print(us)

# Both approaches give the same result.


# ============================================================
# 8. SET INTERSECTION
# ============================================================

# Intersection returns only the common elements.
#
# Symbol: &
# Method: intersection()

a = {1, 2, 3}
b = {2, 3, 4}

intersection_set = a.intersection(b)

print(intersection_set)

# Output:
# {2, 3}


# Another way using the & operator.

result = a & b

print(result)


# ============================================================
# 9. SET DIFFERENCE
# ============================================================

# Difference returns elements that exist in the first set
# but do not exist in the second set.
#
# Symbol: -
# Method: difference()

a = {1, 2, 3}
b = {2, 3, 4}

difference_set = a.difference(b)

print(difference_set)

# Output:
# {1}


# Another way using the - operator.

result = a - b

print(result)


# Difference is directional.

print(b - a)

# Output:
# {4}


# ============================================================
# 10. SYMMETRIC DIFFERENCE
# ============================================================

# Symmetric difference returns elements that are present
# in either set, but not in both.
#
# In simple words:
# It removes the common elements and combines the remaining
# unique elements.
#
# Symbol: ^
# Method: symmetric_difference()

a = {1, 2, 3}
b = {2, 3, 4}

symmetric_set = a.symmetric_difference(b)

print(symmetric_set)

# Output:
# {1, 4}


# Another way using the ^ operator.

result = a ^ b

print(result)


# ============================================================
# 11. IMPORTANT SET METHODS
# ============================================================

a = {1, 2, 3}
b = {2, 3, 4}


# issubset():
# Checks whether all elements of one set exist in another.

x = {1, 2}
y = {1, 2, 3, 4}

print(x.issubset(y))

# Output: True


# issuperset():
# Checks whether a set contains all elements of another set.

print(y.issuperset(x))

# Output: True


# isdisjoint():
# Checks whether two sets have no common elements.

a = {1, 2}
b = {3, 4}

print(a.isdisjoint(b))

# Output: True


# copy():
# Creates a shallow copy of the set.

a = {1, 2, 3}

b = a.copy()

print(b)


# ============================================================
# 12. FROZEN SET
# ============================================================

# A frozenset is an immutable version of a set.
#
# Once created, we cannot add or remove its elements.

s = frozenset([1, 2, 3, 4])

print(s)

# s.add(5)
# AttributeError: 'frozenset' object has no attribute 'add'

# Frozensets can be used as elements of another set
# because they are hashable.

a = frozenset([1, 2])
b = {a}

print(b)


# ============================================================
# 13. REMOVING DUPLICATES FROM A LIST USING SET
# ============================================================

numbers = [1, 2, 2, 3, 4, 4, 5]

# Convert list into a set to remove duplicates.

unique_numbers = set(numbers)

print(unique_numbers)

# Convert it back into a list.

result = list(set(numbers))

print(result)

# Note:
# The original insertion order is not guaranteed here.


# ============================================================
# 14. FIND COMMON ELEMENTS BETWEEN TWO LISTS
# ============================================================

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = set(list1) & set(list2)

print(common)

# Output:
# {3, 4, 5}


# ============================================================
# 15. FIND UNIQUE ELEMENTS IN TWO LISTS
# ============================================================

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

unique_elements = set(list1) ^ set(list2)

print(unique_elements)

# Output:
# {1, 2, 5, 6}


# ============================================================
# 16. SET COMPREHENSION
# ============================================================

# Set comprehension provides a concise way to create sets.
#
# Syntax:
# {expression for item in iterable if condition}

numbers = [1, 2, 2, 3, 4, 4, 5]

squares = {i * i for i in numbers}

print(squares)

# Output:
# {1, 4, 9, 16, 25}


# Create a set of even numbers.

even_numbers = {i for i in range(1, 11) if i % 2 == 0}

print(even_numbers)

# Output:
# {2, 4, 6, 8, 10}


# ============================================================
# 17. TIME COMPLEXITY OF COMMON SET OPERATIONS
# ============================================================

# Add                 : O(1) average
# Remove              : O(1) average
# Search using 'in'   : O(1) average
# Union               : O(len(a) + len(b))
# Intersection        : Depends on the set sizes
# Difference          : Depends on the set sizes
#
# Note:
# These are average-case complexities.
# Actual performance can vary with hash collisions.


# ============================================================
# 18. IMPORTANT POINTS TO REMEMBER
# ============================================================

# 1. Sets are mutable.
# 2. Sets contain only unique elements.
# 3. Sets are unordered and do not support indexing.
# 4. Empty {} creates a dictionary, not a set.
# 5. Use set() to create an empty set.
# 6. Set elements must be hashable.
# 7. Lists and dictionaries cannot be elements of a set.
# 8. Tuples can be elements if all their contents are hashable.
# 9. add() adds one element.
# 10. update() adds multiple elements.
# 11. remove() raises an error if an element is missing.
# 12. discard() does not raise an error if an element is missing.
# 13. pop() removes an arbitrary element.
# 14. clear() removes all elements.
# 15. Union combines unique elements.
# 16. Intersection finds common elements.
# 17. Difference finds elements in one set but not the other.
# 18. Symmetric difference removes common elements.
# 19. Frozenset is an immutable set.
# 20. Sets are useful for duplicate removal and membership checks.


# ============================================================
# 19. PRACTICE QUESTIONS
# ============================================================

# Beginner Level:
#
# 1. Create a set containing five numbers.
# 2. Add an element to an existing set.
# 3. Remove an element using remove() and discard().
# 4. Find the length of a set.
# 5. Check whether an element exists in a set.
# 6. Find the union of two sets.
# 7. Find the intersection of two sets.
#
# Intermediate Level:
#
# 8. Find the difference between two sets.
# 9. Find the symmetric difference between two sets.
# 10. Remove duplicates from a list using sets.
# 11. Find common elements between two lists.
# 12. Check whether one set is a subset of another.
# 13. Find elements that are unique to each of two lists.
# 14. Create a set of squares using set comprehension.
#
# Advanced Level:
#
# 15. Find the intersection of multiple sets.
# 16. Find the union of multiple sets.
# 17. Find duplicate elements in a list using sets.
# 18. Find the missing numbers between 1 and n.
# 19. Find the common characters between two strings.
# 20. Given a list of student subjects, find students
#     who have at least one subject in common.


# ============================================================
# END OF SET NOTES
# ============================================================
