
# ============================================================
# TOPIC: FOR LOOPS IN PYTHON
# ============================================================

# BRIEF:
#
# - A for loop is used to iterate over a sequence or iterable.
# - It executes a block of code for every element.
# - Common iterables: list, tuple, string, dictionary, set, range.
# - range() generates a sequence of numbers.
#
# Syntax:
#
# for variable in iterable:
#     statements
#
# ============================================================
# 1. BASIC FOR LOOP
# ============================================================

n = int(input("Enter a number: "))

for i in range(n):
    print("Hello World")

# If n = 5, Hello World will be printed 5 times.
#
# range(5) generates: 0, 1, 2, 3, 4


# ============================================================
# 2. RANGE FUNCTION
# ============================================================

# range(stop)
for i in range(5):
    print(i)

# Output: 0 1 2 3 4


# range(start, stop)
for i in range(1, 6):
    print(i)

# Output: 1 2 3 4 5


# range(start, stop, step)
for i in range(1, 11, 2):
    print(i)

# Output: 1 3 5 7 9


# Reverse iteration
for i in range(10, 0, -1):
    print(i)

# Output: 10 9 8 7 6 5 4 3 2 1


# ============================================================
# 3. ITERATING OVER A STRING
# ============================================================

name = "Python"

for i in name:
    print(i)

# Output:
# P
# y
# t
# h
# o
# n


# ============================================================
# 4. ITERATING OVER A LIST
# ============================================================

numbers = [10, 20, 30, 40, 50]

for i in numbers:
    print(i)


# ============================================================
# 5. ITERATING OVER A DICTIONARY
# ============================================================

student = {
    "name": "Ananya",
    "age": 25,
    "city": "Mumbai"
}

# Iterating over keys
for key in student:
    print(key)

# Iterating over values
for value in student.values():
    print(value)

# Iterating over key-value pairs
for key, value in student.items():
    print(key, value)


# ============================================================
# 6. BREAK STATEMENT
# ============================================================

# break terminates the loop immediately.

for i in range(1, 11):

    if i == 5:
        break

    print(i)

# Output: 1 2 3 4


# ============================================================
# 7. CONTINUE STATEMENT
# ============================================================

# continue skips the current iteration and moves to the next one.

for i in range(1, 6):

    if i == 3:
        continue

    print(i)

# Output: 1 2 4 5


# ============================================================
# 8. PASS STATEMENT
# ============================================================

# pass is a placeholder statement.
# It does nothing when executed.

for i in range(5):
    pass


# ============================================================
# 9. FOR LOOP WITH ELSE
# ============================================================

# The else block executes when the loop completes normally.
# It does not execute when the loop terminates using break.

for i in range(5):
    print(i)

else:
    print("Loop completed successfully")


# ============================================================
# 10. NESTED FOR LOOPS
# ============================================================

# A loop inside another loop is called a nested loop.

for i in range(1, 4):

    for j in range(1, 4):
        print(i, j)

# Outer loop executes 3 times.
# Inner loop executes 3 times for each outer iteration.
# Total iterations = 3 * 3 = 9


# ============================================================
# 11. ENUMERATE FUNCTION
# ============================================================

# enumerate() provides both index and value while iterating.

fruits = ["Apple", "Banana", "Mango"]

for index, value in enumerate(fruits):
    print(index, value)

# Output:
# 0 Apple
# 1 Banana
# 2 Mango


# ============================================================
# 12. ZIP FUNCTION
# ============================================================

# zip() combines multiple iterables element by element.

names = ["Ananya", "Rahul", "Priya"]
ages = [25, 24, 23]

for name, age in zip(names, ages):
    print(name, age)


# ============================================================
# 13. IMPORTANT POINTS
# ============================================================

# 1. for loops iterate over iterables.
# 2. range() generates a sequence of integers.
# 3. The stop value in range() is excluded.
# 4. break terminates the loop.
# 5. continue skips the current iteration.
# 6. pass does nothing.
# 7. else executes when the loop completes without break.
# 8. Nested loops are loops inside other loops.
# 9. enumerate() provides index and value.
# 10. zip() iterates over multiple iterables together.


# ============================================================
# END OF FOR LOOPS
# ============================================================
