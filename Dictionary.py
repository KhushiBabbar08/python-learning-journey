# ============================================================
# TOPIC: DICTIONARIES IN PYTHON
# ============================================================

# BRIEF:
#
# - A Dictionary stores data in KEY-VALUE pairs.
# - Dictionaries are MUTABLE (we can add, update and delete elements).
# - Keys must be UNIQUE and IMMUTABLE (e.g. int, str, tuple).
# - Values can be of ANY data type and can be modified.
# - Dictionaries maintain INSERTION ORDER (Python 3.7+).
# - Dictionaries are HETEROGENEOUS: keys and values can have different data types.
# - Dictionaries are accessed using KEYS instead of numerical indexes.
# - Dictionary keys must be hashable.

#
# ============================================================
# 1. CREATING A DICTIONARY
# ============================================================

# Empty dictionary
d = {}

# Dictionary with key-value pairs
d = {
    10: "Hello",
    20: 56,
    "name": "Ananya",
    "age": 25
}

print(d)

# Accessing values using keys
print(d[10])           # Hello
print(d["name"])       # Ananya

# Using get() to access values
print(d.get("age"))    # 25
print(d.get("city"))   # None

# get() avoids KeyError if the key does not exist.
# We can also provide a default value.
print(d.get("city", "Not Found"))


#
# ============================================================
# 2. ADDING AND UPDATING ELEMENTS
# ============================================================

d = {10: "Hello", 20: 56}

# Adding a new key-value pair
d[30] = 100

# Updating an existing value
d[10] = "Python"

# Adding or updating multiple elements using update()
d.update({40: 400, 50: 500})

print(d)

# NOTE:
# If the key already exists, its value gets updated.
# If the key does not exist, a new key-value pair is added.


#
# ============================================================
# 3. DELETING ELEMENTS
# ============================================================

d = {
    10: "Hello",
    20: 56,
    30: 100
}

# Using del to delete a particular key
del d[20]

# Using pop() to remove a key and return its value
removed_value = d.pop(30)
print(removed_value)

# Using popitem() to remove the last inserted item
last_item = d.popitem()
print(last_item)

# Using clear() to remove all elements
d.clear()

print(d)  # {}


#
# ============================================================
# 4. ITERATING THROUGH A DICTIONARY
# ============================================================

d = {
    "name": "Ananya",
    "age": 25,
    "city": "Mumbai"
}

# Iterating through keys (default behaviour)
for key in d:
    print(key)

# Explicitly iterating through keys
for key in d.keys():
    print(key)

# Iterating through values
for value in d.values():
    print(value)

# Iterating through both keys and values
for key, value in d.items():
    print(f"Key: {key}, Value: {value}")

# IMPORTANT:
# keys()  -> Returns all keys.
# values() -> Returns all values.
# items() -> Returns key-value pairs as tuples.


#
# ============================================================
# 5. IMPORTANT DICTIONARY METHODS
# ============================================================

d = {
    10: "Python",
    20: "Java",
    30: "C#"
}

# keys() - Returns all keys
print(d.keys())

# values() - Returns all values
print(d.values())

# items() - Returns all key-value pairs
print(d.items())

# get() - Returns the value associated with a key
print(d.get(10))

# update() - Adds or updates key-value pairs
d.update({40: "JavaScript"})

# pop() - Removes a particular key
d.pop(20)

# popitem() - Removes the last inserted key-value pair
d.popitem()

# copy() - Creates a shallow copy
new_dict = d.copy()

# clear() - Removes all elements
# d.clear()

print(d)


#
# ============================================================
# 6. CHECKING WHETHER A KEY EXISTS
# ============================================================

d = {
    "name": "Ananya",
    "age": 25
}

# Using the 'in' operator
if "name" in d:
    print("Key exists")

# Using the 'not in' operator
if "city" not in d:
    print("Key does not exist")

# IMPORTANT:
# 'in' checks dictionary KEYS by default, not values.


#
# ============================================================
# 7. SHALLOW COPY AND DEEP COPY
# ============================================================

# SHALLOW COPY:
# Creates a new outer dictionary but nested mutable objects
# are still shared between the original and copied dictionary.

import copy

original = {
    "name": "Ananya",
    "marks": [80, 90, 95]
}

shallow = original.copy()

# Modifying the nested list affects both dictionaries
shallow["marks"][0] = 100

print(original)
print(shallow)

# DEEP COPY:
# Creates an independent copy, including nested objects.

deep = copy.deepcopy(original)

deep["marks"][1] = 50

print(original)
print(deep)

# IMPORTANT:
# copy() -> Shallow copy
# deepcopy() -> Deep copy


#
# ============================================================
# 8. COUNTING FREQUENCY OF ELEMENTS USING DICTIONARY
# ============================================================

# Problem: Count how many times each element occurs in a list.

l = [1, 1, 1, 2, 2, 3, 3, 3]

frequency = {}

for i in l:

    if i in frequency:
        frequency[i] += 1

    else:
        frequency[i] = 1

print(frequency)

# OUTPUT:
# {1: 3, 2: 2, 3: 3}

# Explanation:
# If the element already exists as a key, increment its count.
# Otherwise, create a new key with an initial count of 1.


#
# ============================================================
# 9. DICTIONARY COMPREHENSION
# ============================================================

# Dictionary comprehension provides a short way to create dictionaries.

# Syntax:
# {key: value for item in iterable if condition}

# Example: Create a dictionary of numbers and their squares.

squares = {
    i: i ** 2
    for i in range(1, 6)
}

print(squares)

# OUTPUT:
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}


# Example: Create a dictionary containing only even numbers.

even_squares = {
    i: i ** 2
    for i in range(1, 11)
    if i % 2 == 0
}

print(even_squares)


#
# ============================================================
# 10. NESTED DICTIONARY
# ============================================================

# A dictionary inside another dictionary is called a nested dictionary.

students = {
    1: {
        "name": "Ananya",
        "age": 25
    },

    2: {
        "name": "Rahul",
        "age": 24
    }
}

# Accessing nested dictionary values
print(students[1]["name"])
print(students[2]["age"])

# Updating nested dictionary values
students[1]["age"] = 26

# Adding a new student
students[3] = {
    "name": "Priya",
    "age": 23
}

print(students)


#
# ============================================================
# 11. IMPORTANT DICTIONARY OPERATIONS
# ============================================================

d = {"a": 10, "b": 20, "c": 30}

# Length of dictionary
print(len(d))             # 3

# Get value using key
print(d["a"])             # 10

# Check whether key exists
print("b" in d)           # True

# Get all keys
print(list(d.keys()))

# Get all values
print(list(d.values()))

# Convert dictionary items into a list
print(list(d.items()))

# Create a dictionary with default values
new_dict = dict.fromkeys(["a", "b", "c"], 0)

print(new_dict)
# {'a': 0, 'b': 0, 'c': 0}


#
# ============================================================
# 12. IMPORTANT POINTS TO REMEMBER
# ============================================================

# 1. Dictionary stores data in key-value pairs.
# 2. Keys must be unique.
# 3. Keys must be immutable/hashable.
# 4. Values can be duplicated and can contain mutable objects.
# 5. Dictionaries are mutable.
# 6. Dictionaries preserve insertion order.
# 7. Dictionary access is based on keys, not positional indexes.
# 8. Accessing a missing key using d[key] raises KeyError.
# 9. get() returns None (or a default value) for a missing key.
# 10. Dictionary keys are case-sensitive.
# 11. Dictionary keys must be hashable; lists and dictionaries
#     cannot be used as keys.
# 12. Values can be lists, dictionaries, tuples, sets, etc.
#
# Average time complexity:
# Access   -> O(1)
# Insert   -> O(1)
# Update   -> O(1)
# Delete   -> O(1)
# Search   -> O(n) when searching through values.


#
# ============================================================
# 13. PRACTICE QUESTIONS
# ============================================================

# Q1. Create a dictionary containing employee ID, name and salary.

# Q2. Count the frequency of every character in a string.
# Example: "banana" -> {'b': 1, 'a': 3, 'n': 2}

# Q3. Find the key having the maximum value in a dictionary.

# Q4. Merge two dictionaries.

# Q5. Sort a dictionary by its values.

# Q6. Remove duplicate values from a dictionary.

# Q7. Create a dictionary containing numbers from 1 to 10
#     and their cubes.

# Q8. Find common keys between two dictionaries.

# Q9. Find the sum of all values in a dictionary.

# Q10. Convert two lists into a dictionary.
# Example:
# keys = ["name", "age", "city"]
# values = ["Ananya", 25, "Mumbai"]
# Expected: {'name': 'Ananya', 'age': 25, 'city': 'Mumbai'}

# ============================================================
# END OF DICTIONARIES
# ============================================================