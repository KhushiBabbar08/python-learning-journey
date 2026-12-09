#Functions in python
#A function is a block of code that is designed to perform a specific task.

# To define a function in python, we use the def keyword followed by the function name and parentheses. 
# The code block within every function starts with a colon (:) and is indented.

def Myfunction():
    print("Hello World")

Myfunction() #calling the function

def calculateAge(currentyear,birthyear): #These are parameters of the function
    age = currentyear - birthyear
    print("Your age is: ", age)

calculateAge(2026, 2000) #these are arguments of the function. The values of the arguments are passed to the parameters of the function.

# The above example is of positional arguments. The order of the arguments matters. If we change the order of the arguments, the output will be different.

# Types of arguments in python functions:
# 1. Positional arguments: The order of the arguments matters. The values of the arguments are passed to the parameters of the function in the order they are defined.
# 2. Keyword arguments: The order of the arguments does not matter. The values of the arguments are passed to the parameters of the function using the parameter names.
# 3. Default arguments: The parameters of the function can have default values. If the value of the argument is not provided, the default value will be used.

#keword arguments
def calculateAge(currentyear,birthyear): #These are parameters of the function
    age = currentyear - birthyear
    print("Your age is: ", age) 

calculateAge(birthyear=2000, currentyear=2026) #these are arguments of the function. The values of the arguments are passed to the parameters of the function.  

#default arguments
def calculateAge(currentyear,birthyear=2000): #These are default parameters of the function
    age = currentyear - birthyear
    print("Your age is: ", age)

calculateAge(2026) #these are arguments of the function. The values of the arguments are passed to the parameters of the function.

#return statement in python functions
# The return statement is used to exit a function and return a value.
def calculateAge(currentyear,birthyear):
    age = currentyear - birthyear
    return age

result = calculateAge(2026, 2000)
print("Your age is: ", result)  

