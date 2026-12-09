# ============================================================
# PYTHON WHILE LOOPS
# ============================================================

# A while loop repeatedly executes a block of code as long as
# its condition evaluates to True.
#
# It is useful when we do not know the number of iterations
# in advance.
#
# Syntax:
#
# while condition:
#     statements
#
# IMPORTANT:
# Update the loop variable so that the condition eventually
# becomes False. Otherwise, the loop may run indefinitely.


# ============================================================
# 1. BASIC WHILE LOOP
# ============================================================

a = 1

while a <= 5:
    print(a)
    a += 1

# Output:
# 1
# 2
# 3
# 4
# 5


# ============================================================
# 2. WHILE LOOP WITH USER INPUT
# ============================================================

# Keep asking the user to enter a number until they enter 0.

number = int(input("Enter a number (0 to stop): "))

while number != 0:
    print("You entered:", number)
    number = int(input("Enter another number (0 to stop): "))

print("Loop stopped.")


# ============================================================
# 3. WHILE LOOP WITH ELSE
# ============================================================

# The else block executes when the while condition becomes
# False normally. It does not execute if the loop exits
# using break.

i = 1

while i <= 3:
    print(i)
    i += 1
else:
    print("Loop completed.")


# ============================================================
# 4. BREAK STATEMENT
# ============================================================

# break immediately terminates the loop.

i = 1

while i <= 10:
    if i == 5:
        break

    print(i)
    i += 1

# Output:
# 1
# 2
# 3
# 4


# ============================================================
# 5. CONTINUE STATEMENT
# ============================================================

# continue skips the remaining statements in the current
# iteration and moves to the next iteration.

i = 0

while i < 5:
    i += 1

    if i == 3:
        continue

    print(i)

# Output:
# 1
# 2
# 4
# 5


# ============================================================
# 6. NESTED WHILE LOOPS
# ============================================================

# A while loop inside another while loop is called
# a nested while loop.

i = 1

while i <= 3:
    j = 1

    while j <= 3:
        print(i, j)
        j += 1

    i += 1


# ============================================================
# 7. QUEST 1: SEPARATE EACH DIGIT OF A NUMBER
# ============================================================

# Accept a number and print each digit on a new line.
# The digits are printed in their original left-to-right order.

number = int(input("Enter a number: "))

number = abs(number)

if number == 0:
    print(0)
else:
    digits = []

    while number > 0:
        digit = number % 10
        digits.append(digit)
        number //= 10

    # Digits were extracted from right to left.
    # Traverse the collected digits in reverse order.
    for digit in reversed(digits):
        print(digit)

# Example:
# Input: 1234
# Output:
# 1
# 2
# 3
# 4


# ============================================================
# 8. QUEST 2: ACCEPT A NUMBER AND PRINT ITS REVERSE
# ============================================================

number = int(input("Enter a number: "))

original_number = number
sign = -1 if number < 0 else 1
number = abs(number)

reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

reverse *= sign

print("Original number:", original_number)
print("Reversed number:", reverse)

# Example:
# Input: 1234
# Output: 4321
#
# Note:
# Leading zeroes disappear when reversing an integer.
# For example, reversing 1200 produces 21.


# ============================================================
# 9. QUEST 3: CHECK WHETHER A NUMBER IS PALINDROMIC
# ============================================================

# A palindrome number reads the same forward and backward.
# Examples: 121, 1331, 7
# Not palindromes: 123, 120, -121

number = int(input("Enter a number: "))

original_number = number
temp = abs(number)
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

if original_number >= 0 and original_number == reverse:
    print(original_number, "is a palindrome number.")
else:
    print(original_number, "is not a palindrome number.")

# Example:
# Input: 121
# Output: 121 is a palindrome number.


# ============================================================
# 10. QUEST 4: RANDOM NUMBER GUESSING GAME
# ============================================================

# The computer generates a random number.
# The user keeps guessing until the correct number is entered.

import random

secret_number = random.randint(1, 100)
attempts = 0

print("Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")

guess = 0

while guess != secret_number:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Try a higher number.")

    elif guess > secret_number:
        print("Too high! Try a lower number.")

    else:
        print("Congratulations! You guessed the number.")
        print("Number of attempts:", attempts)


# ============================================================
# 11. IMPORTANT POINTS TO REMEMBER
# ============================================================

# 1. A while loop executes as long as its condition is True.
# 2. Use a condition that can eventually become False.
# 3. Update loop variables to avoid infinite loops.
# 4. break terminates the loop immediately.
# 5. continue skips the current iteration.
# 6. else executes when the loop finishes normally.
# 7. A while loop can be nested inside another while loop.
# 8. Use // for integer division.
# 9. Use % to extract the last digit of a number.
# 10. Use random.randint(a, b) to generate a random integer
#     between a and b, including both endpoints.


# ============================================================
# 12. ADDITIONAL PRACTICE QUESTIONS
# ============================================================

# Beginner Level:
#
# 1. Print numbers from 1 to 100 using a while loop.
# 2. Print all even numbers between 1 and 50.
# 3. Print all odd numbers between 1 and 50.
# 4. Calculate the sum of the first n natural numbers.
# 5. Print the multiplication table of a given number.
#
# Intermediate Level:
#
# 6. Count the number of digits in an integer.
# 7. Calculate the sum of the digits of a number.
# 8. Calculate the product of the digits of a number.
# 9. Find the factorial of a number using a while loop.
# 10. Check whether a number is an Armstrong number.
# 11. Print the Fibonacci series up to n terms.
# 12. Keep accepting numbers until the user enters a negative
#     number, then print their sum.
#
# Advanced Level:
#
# 13. Create a guessing game with a maximum of 7 attempts.
# 14. Create a menu-driven calculator using a while loop.
# 15. Find the greatest common divisor (GCD) of two numbers
#     using the Euclidean algorithm.


# ============================================================
# END OF WHILE LOOP NOTES
# ============================================================
