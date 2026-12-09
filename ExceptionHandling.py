# ============================================================
# TOPIC: EXCEPTION HANDLING IN PYTHON
# ============================================================

# BRIEF:
#
# - Exception handling is used to handle runtime errors without
#   abruptly terminating the program.
#
# - Python provides the following keywords:
#
#   1. try      -> Contains code that might generate an exception.
#   2. except   -> Handles the exception.
#   3. else     -> Executes only when no exception occurs.
#   4. finally  -> Executes whether an exception occurs or not.
#   5. raise    -> Manually raises an exception.
#
# - An exception is an error that occurs during program execution.
#
# - Exception handling helps maintain the normal flow of a program.


# ============================================================
# 1. BASIC TRY AND EXCEPT
# ============================================================

# try block contains code that might generate an exception.
# except block handles the exception if it occurs.

try:
    print(10 / 0)

except Exception as e:
    print("Error Occurred:", e)

# OUTPUT:
# Error Occurred: division by zero

# Explanation:
# 10 / 0 generates a ZeroDivisionError.
# The except block catches the exception instead of terminating
# the program unexpectedly.


# ============================================================
# 2. TRY, EXCEPT, ELSE AND FINALLY
# ============================================================

# try:
#     Code that might generate an exception.
#
# except:
#     Executes if an exception occurs.
#
# else:
#     Executes only if no exception occurs in the try block.
#
# finally:
#     Executes regardless of whether an exception occurs or not.


# Example 1: Exception occurs

try:
    print(10 / 0)

except Exception as e:
    print("Error Occurred:", e)

else:
    print("No exception occurred!")

finally:
    print("Finally block will execute no matter what!")


# Example 2: No exception occurs

try:
    print(10 / 2)

except Exception as e:
    print("Error Occurred:", e)

else:
    print("No exception occurred!")

finally:
    print("Finally block will execute no matter what!")


# IMPORTANT:
# If an exception occurs:
# try -> except -> finally
#
# If no exception occurs:
# try -> else -> finally


# ============================================================
# 3. HANDLING SPECIFIC EXCEPTIONS
# ============================================================

# Instead of catching every exception using Exception,
# we can catch specific exceptions.

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print(a / b)

except ZeroDivisionError:
    print("Cannot divide a number by zero!")

except ValueError:
    print("Please enter valid integer values!")

except Exception as e:
    print("Unexpected error:", e)


# Common Python Exceptions:
#
# 1. ZeroDivisionError -> Dividing a number by zero.
# 2. ValueError        -> Invalid value conversion.
# 3. TypeError         -> Operation on incompatible data types.
# 4. IndexError        -> Accessing an invalid list index.
# 5. KeyError          -> Accessing a missing dictionary key.
# 6. NameError         -> Using an undefined variable.
# 7. FileNotFoundError -> Accessing a file that does not exist.
# 8. AttributeError    -> Accessing a missing attribute.
# 9. ImportError       -> Error while importing a module.
# 10. ModuleNotFoundError -> Importing a module that does not exist.


# ============================================================
# 4. HANDLING MULTIPLE EXCEPTIONS
# ============================================================

# We can handle multiple exceptions using separate except blocks.

try:
    a = int("10")
    b = 0

    print(a / b)

except (ValueError, ZeroDivisionError) as e:
    print("Exception occurred:", e)


# ============================================================
# 5. USING RAISE KEYWORD
# ============================================================

# raise is used to manually generate an exception.
#
# Syntax:
# raise ExceptionType("Error message")


# Example 1: Raising an exception manually

# raise ValueError("Welcome to the Club!")


# Example 2: Raising an exception based on a condition

age = 16

try:
    if age < 18:
        raise ValueError("You must be at least 18 years old!")

    print("You are eligible.")

except ValueError as e:
    print("Error:", e)


# ============================================================
# 6. CUSTOM EXCEPTIONS
# ============================================================

# Python allows us to create our own exception classes.
#
# A custom exception generally inherits from the Exception class.

class InvalidAgeError(Exception):
    pass


def check_age(age):

    if age < 18:
        raise InvalidAgeError("Age must be 18 or above!")

    print("Eligible for registration.")


try:
    check_age(16)

except InvalidAgeError as e:
    print("Custom Exception:", e)


# ============================================================
# 7. ELSE BLOCK IN EXCEPTION HANDLING
# ============================================================

# The else block executes only when the try block completes
# successfully without raising an exception.

try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Invalid input!")

else:
    print("You entered:", num)
    print("Square:", num ** 2)


# ============================================================
# 8. FINALLY BLOCK IN EXCEPTION HANDLING
# ============================================================

# The finally block executes whether an exception occurs or not.
#
# It is commonly used for cleanup operations such as:
# - Closing files.
# - Releasing resources.
# - Closing database connections.


try:
    file = open("sample.txt", "r")

    print(file.read())

except FileNotFoundError:
    print("File does not exist!")

finally:
    print("Execution completed.")


# Better approach for file handling:
# Use 'with' statement because it automatically closes the file.

# with open("sample.txt", "r") as file:
#     print(file.read())


# ============================================================
# 9. NESTED TRY AND EXCEPT
# ============================================================

# We can place one try-except block inside another try block.

try:

    print("Outer try block")

    try:
        print(10 / 0)

    except ZeroDivisionError:
        print("Inner exception handled!")

except Exception as e:
    print("Outer exception:", e)


# ============================================================
# 10. EXCEPTION PROPAGATION
# ============================================================

# If an exception is not handled in the current function,
# it propagates to the calling function.
#
# The calling function can handle that exception.

def divide(a, b):
    return a / b


def calculate():

    try:
        result = divide(10, 0)
        print(result)

    except ZeroDivisionError:
        print("Exception handled in calculate()")


calculate()


# ============================================================
# 11. RERAISE AN EXCEPTION
# ============================================================

# We can use 'raise' without arguments inside an except block
# to re-raise the currently handled exception.

try:
    print(10 / 0)

except ZeroDivisionError:
    print("Logging the exception before raising it again.")

    # Re-raises the original exception.
    # Uncomment to execute:
    # raise


# ============================================================
# 12. IMPORTANT POINTS TO REMEMBER
# ============================================================

# 1. try block contains potentially risky code.
# 2. except block handles exceptions.
# 3. else executes only when no exception occurs in try.
# 4. finally executes whether an exception occurs or not.
# 5. raise is used to manually throw an exception.
# 6. Custom exceptions can be created by inheriting from Exception.
# 7. Multiple except blocks can be used.
# 8. Specific exceptions should generally be caught before
#    generic exceptions.
# 9. Exception propagation moves an unhandled exception
#    up the call stack.
# 10. Use 'as e' to access the exception object.
# 11. Avoid using empty except blocks because they hide errors.
# 12. Use finally or context managers for resource cleanup.


# ============================================================
# 13. PRACTICE QUESTIONS
# ============================================================

# Q1. Write a program to divide two numbers and handle
#     ZeroDivisionError.

# Q2. Take user input and handle ValueError if the user
#     enters something other than an integer.

# Q3. Write a program to access an invalid list index
#     and handle IndexError.

# Q4. Write a program to access a missing dictionary key
#     and handle KeyError.

# Q5. Create a custom exception called InsufficientBalanceError.
#     Raise it when a withdrawal amount exceeds the balance.

# Q6. Write a program demonstrating try, except, else and finally.

# Q7. Write a function that accepts age and raises ValueError
#     if the age is negative.

# Q8. Demonstrate nested try-except blocks.

# Q9. Write a program that handles multiple exceptions
#     using a single except block.

# Q10. Demonstrate exception propagation using two functions.


# ============================================================
# END OF EXCEPTION HANDLING
# ============================================================