
# ============================================================
# PYTHON LISTS
# ============================================================

# Data structures are used to store and organize data in a way
# that allows efficient access and modification.
#
# Python has four main built-in collection data structures:
#
# 1. List       - Ordered and mutable
# 2. Tuple      - Ordered and immutable
# 3. Set        - Unordered collection of unique elements
# 4. Dictionary - Key-value pairs
#
# Custom data structures can also be created using classes.


# ============================================================
# 1. INTRODUCTION TO LISTS
# ============================================================

# A list is a collection of items that is:
#
# 1. Ordered       - Elements maintain their insertion order.
# 2. Mutable       - Elements can be modified after creation.
# 3. Allows duplicates - Duplicate values are permitted.
# 4. Heterogeneous - Can contain different data types.
#
# Lists are created using square brackets [].

a = [1, 2, 3, 4, 5, 5, 4, 6.5, True, "Hello"]

print(a)

# Output:
# [1, 2, 3, 4, 5, 5, 4, 6.5, True, 'Hello']


# ============================================================
# 2. ACCESSING LIST ELEMENTS (INDEXING)
# ============================================================

# Indexing starts from 0.
#
# Positive indexing:
# 0, 1, 2, 3, ...
#
# Negative indexing:
# -1, -2, -3, ...
#
# -1 represents the last element.

a = [10, 20, 30, 40, 50]

print(a[0])   # First element: 10
print(a[1])   # Second element: 20
print(a[-1])  # Last element: 50
print(a[-2])  # Second last element: 40


# ============================================================
# 3. LIST SLICING
# ============================================================

# Syntax:
# list[start:stop:step]
#
# Start: Starting index (included)
# Stop: Ending index (excluded)
# Step: Number of positions to skip

a = [10, 20, 30, 40, 50, 60]

print(a[0:3])   # [10, 20, 30]
print(a[1:4])   # [20, 30, 40]
print(a[:3])    # [10, 20, 30]
print(a[2:])    # [30, 40, 50, 60]
print(a[::2])   # [10, 30, 50]
print(a[::-1])  # [60, 50, 40, 30, 20, 10]

# Important:
# The stop index is excluded.
# Slicing creates a new list.


# ============================================================
# 4. TRAVERSING A LIST
# ============================================================

# Traversing means accessing each element of a list one by one.

a = [10, 20, 30, 40, 50]


# Method 1: Using range() and len()

for i in range(len(a)):
    print(a[i])


# Method 2: Directly using a for loop

for i in a:
    print(i)


# Method 3: Using enumerate()
# enumerate() provides both index and value.

for index, value in enumerate(a):
    print("Index:", index, "Value:", value)


# ============================================================
# 5. LIST MUTABILITY
# ============================================================

# Lists are mutable.
# This means we can modify elements after creating a list.

a = [10, 20, 30, 40]

a[0] = "Python"

print(a)

# Output:
# ['Python', 20, 30, 40]


# ============================================================
# 6. FUNCTIONS AND METHODS IN PYTHON
# ============================================================

# Functions:
# Independent reusable blocks of code.
# Example: len(), sum(), max(), min(), print()
#
# Methods:
# Functions associated with a particular object.
# They are called using the object followed by a dot.
# Example: append(), remove(), sort()

a = [10, 20, 30]

print(len(a))
print(sum(a))
print(max(a))
print(min(a))

# dir() displays available attributes and methods.

print(dir(list))

# help() provides documentation about a method.

help(list.append)


# ============================================================
# 7. IMPORTANT LIST METHODS
# ============================================================

a = [10, 20, 30]

# append(): Adds one element at the end.

a.append(40)
print(a)

# Output: [10, 20, 30, 40]


# extend(): Adds multiple elements to the end.

a.extend([50, 60])
print(a)

# Output: [10, 20, 30, 40, 50, 60]


# insert(): Inserts an element at a specified index.

a.insert(1, 15)
print(a)

# Output: [10, 15, 20, 30, 40, 50, 60]


# remove(): Removes the first occurrence of a value.

a.remove(30)
print(a)


# pop(): Removes and returns an element.
# By default, it removes the last element.

removed = a.pop()
print("Removed:", removed)
print(a)

# Remove an element using its index.

a.pop(0)
print(a)


# index(): Returns the index of the first occurrence.

a = [10, 20, 30, 20]

print(a.index(20))

# Output: 1


# count(): Counts occurrences of an element.

print(a.count(20))

# Output: 2


# sort(): Sorts the original list in ascending order.

numbers = [5, 2, 8, 1, 3]

numbers.sort()
print(numbers)

# Output: [1, 2, 3, 5, 8]


# Sort in descending order.

numbers.sort(reverse=True)
print(numbers)

# Output: [8, 5, 3, 2, 1]


# reverse(): Reverses the original list.

numbers.reverse()
print(numbers)


# copy(): Creates a shallow copy of the list.

a = [10, 20, 30]
b = a.copy()

print(b)


# clear(): Removes all elements from the list.

a.clear()
print(a)

# Output: []


# ============================================================
# 8. POSITIVE AND NEGATIVE NUMBERS FROM A LIST
# ============================================================

numbers = [1, -2, 3, -4, 5, -6]

# Print all positive numbers.

print("Positive numbers:")

for i in numbers:
    if i > 0:
        print(i)


# Print all negative numbers.

print("Negative numbers:")

for i in numbers:
    if i < 0:
        print(i)


# ============================================================
# 9. FIND THE SUM AND MEAN OF LIST ELEMENTS
# ============================================================

numbers = [10, 20, 30, 40, 50]

# Sum of all elements.

total = sum(numbers)

print("Sum:", total)


# Mean = Sum of elements / Number of elements

mean = total / len(numbers)

print("Mean:", mean)

# Output:
# Sum: 150
# Mean: 30.0


# ============================================================
# 10. FIND THE GREATEST ELEMENT IN A LIST
# ============================================================

numbers = [10, 50, 20, 80, 30]

# Method 1: Using a loop

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Greatest element:", largest)


# Method 2: Using indexing

largest = numbers[0]
index = 0

for i in range(len(numbers)):
    if numbers[i] > largest:
        largest = numbers[i]
        index = i

print("Greatest element:", largest)
print("Index of greatest element:", index)


# Method 3: Using built-in functions

print("Greatest element:", max(numbers))


# ============================================================
# 11. FIND THE SECOND GREATEST DISTINCT ELEMENT
# ============================================================

numbers = [10, 50, 20, 80, 30, 80]

largest = float("-inf")
second_largest = float("-inf")

for i in numbers:

    if i > largest:
        second_largest = largest
        largest = i

    elif i > second_largest and i != largest:
        second_largest = i


if second_largest == float("-inf"):
    print("Second greatest element does not exist")
else:
    print("Second greatest element:", second_largest)

# Output:
# Second greatest element: 50

# Important:
# We use float("-inf") so that the solution also works
# when all numbers in the list are negative.
#
# This solution finds the second greatest DISTINCT value.


# ============================================================
# 12. CHECK WHETHER A LIST IS SORTED
# ============================================================

numbers = [1, 2, 3, 4, 5]

check = True

# Compare each element with the next element.
# Therefore, iterate only till len(numbers) - 1.

for i in range(len(numbers) - 1):

    if numbers[i] > numbers[i + 1]:
        check = False
        break

print("List is sorted:", check)

# Output:
# List is sorted: True

# Note:
# This checks whether the list is sorted in ascending order.


# ============================================================
# 13. SEARCH AN ELEMENT IN A LIST
# ============================================================

numbers = [10, 20, 30, 40, 50]

search_element = 30

if search_element in numbers:
    print("Element found")
else:
    print("Element not found")


# Linear search using a loop.

for i in range(len(numbers)):

    if numbers[i] == search_element:
        print("Element found at index:", i)
        break

else:
    print("Element not found")


# ============================================================
# 14. REVERSE A LIST
# ============================================================

numbers = [10, 20, 30, 40, 50]

# Method 1: Using slicing

print(numbers[::-1])


# Method 2: Using reverse()

numbers.reverse()
print(numbers)


# Method 3: Using reversed()

numbers = [10, 20, 30, 40, 50]

result = list(reversed(numbers))

print(result)


# ============================================================
# 15. REMOVE DUPLICATES FROM A LIST
# ============================================================

numbers = [1, 2, 2, 3, 4, 4, 5]

# Method 1: Using set()
# Note: A set does not guarantee the original list order.

result = list(set(numbers))

print(result)


# Method 2: Preserving insertion order

result = []

for i in numbers:

    if i not in result:
        result.append(i)

print(result)

# Output:
# [1, 2, 3, 4, 5]


# ============================================================
# 16. LIST COMPREHENSION
# ============================================================

# List comprehension provides a concise way to create lists.
#
# Syntax:
# [expression for item in iterable if condition]

numbers = [1, 2, 3, 4, 5, 6]

# Create a list of squares.

squares = [i * i for i in numbers]

print(squares)

# Output:
# [1, 4, 9, 16, 25, 36]


# Create a list containing only even numbers.

even_numbers = [i for i in numbers if i % 2 == 0]

print(even_numbers)

# Output:
# [2, 4, 6]


# Create a list containing only odd numbers.

odd_numbers = [i for i in numbers if i % 2 != 0]

print(odd_numbers)


# ============================================================
# 17. NESTED LISTS
# ============================================================

# A list can contain another list.
# Such a list is called a nested list.

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix)

# Access the first nested list.

print(matrix[0])

# Access an individual element.

print(matrix[1][2])

# Output:
# 6


# Traverse a nested list.

for row in matrix:

    for element in row:
        print(element)


# ============================================================
# 18. COPYING LISTS
# ============================================================

# Direct assignment does not create a new independent list.
# Both variables refer to the same list.

a = [10, 20, 30]

b = a

b.append(40)

print(a)
print(b)

# Both lists show [10, 20, 30, 40]


# Shallow copy using copy()

a = [10, 20, 30]

b = a.copy()

b.append(40)

print(a)  # [10, 20, 30]
print(b)  # [10, 20, 30, 40]


# ============================================================
# 19. TIME COMPLEXITY OF COMMON LIST OPERATIONS
# ============================================================

# Access by index       : O(1)
# Append                : O(1) amortized
# Insert at beginning   : O(n)
# Remove by value       : O(n)
# Pop from end           : O(1)
# Search using 'in'     : O(n)
# Sorting               : O(n log n)
# Traversing            : O(n)


# ============================================================
# 20. IMPORTANT POINTS TO REMEMBER
# ============================================================

# 1. Lists are ordered and mutable.
# 2. Lists allow duplicate values.
# 3. Lists can contain different data types.
# 4. Indexing starts from 0.
# 5. Negative indexing starts from -1.
# 6. Slicing follows [start:stop:step].
# 7. append() adds one element.
# 8. extend() adds multiple elements.
# 9. insert() adds an element at a specified position.
# 10. remove() removes by value.
# 11. pop() removes by index and returns the removed value.
# 12. sort() modifies the original list.
# 13. sorted() returns a new sorted list.
# 14. reverse() modifies the original list.
# 15. List comprehension creates lists concisely.
# 16. Lists can contain other lists.
# 17. Lists are dynamic in size.


# ============================================================
# 21. PRACTICE QUESTIONS
# ============================================================

# Beginner Level:
#
# 1. Create a list of 10 numbers and print all elements.
# 2. Find the sum of all elements in a list.
# 3. Find the average of all elements in a list.
# 4. Count the number of even and odd elements.
# 5. Find the smallest element in a list.
# 6. Reverse a list without using reverse() or slicing.
#
# Intermediate Level:
#
# 7. Find the second largest distinct element.
# 8. Remove duplicates while preserving the original order.
# 9. Check whether a list is sorted in ascending order.
# 10. Find the frequency of each element in a list.
# 11. Move all zeroes to the end of a list.
# 12. Find common elements between two lists.
# 13. Merge two sorted lists into one sorted list.
# 14. Rotate a list to the right by k positions.
# 15. Find the missing number from a list containing
#     numbers from 1 to n.
#
# Advanced Level:
#
# 16. Find all pairs whose sum equals a target value.
# 17. Find the maximum sum of a contiguous subarray.
# 18. Flatten a nested list.
# 19. Find the intersection of two lists without duplicates.
# 20. Implement linear search and binary search.
#
# ============================================================
# END OF LIST NOTES
# ============================================================
