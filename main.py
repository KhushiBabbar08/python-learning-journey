print("I am khushi");
print("I am learning python");


a = 'b'
m=65
print(a)

print(type(a))
print(ord(a)) #connvert into ascii value
print(chr(m)) #convert into character

#positive and negative indexing

#String slicing

name = 'Khushi Babbar'

name[0]  # Access the first character
name[-1]  # Access the last character
name[0:5]  # Slice the string from index 0 to 4 name[] space will be count as an index
#if no value send in the start index then it will take 0 as default and if no value send in the end index then it will take the length of the string as default
name[6:12]  # Slice the string from index 6 to 11
#last argument in the slicing is step size which is bydefault 1
name[0:12:2]  # Slice the string from index 0 to 11 with a step size of 2
print(name[::2])  # Slice the string from start to end with a step size of 2
print(name[::-1])  # Reverse the string using slicing
print(name[::]) #Print the whole string using slicing

# Type conversion
#int(),float(),str(),bool() <- Type conversion functions
a=12
print(type(a))
a= str(a)
print(type(a))
n=12
print(bool(n)) #if n is 0 then it will return False and if n is any other number then it will return True
#truthy values are values that evaluate to True in a boolean context, while falsy values are values that evaluate to False. 
# In Python, the following values are considered falsy : total of 7 falsy values
# false, None, 0, 0.0, '', [], {}, set(), range(0)

#There are 2 types of converions implicit and explicit conversion
#int() ,float(), str(), bool() are explicit conversion functions, 
# while implicit conversion is done automatically by Python when performing operations between different data types.

#Example implicit conversion
a= 5
b= 2.5
c= a+b # here a is int and b is float, so python will convert a into float and then perform the addition 
print(c) 


#formatted strings and unformatted strings
#formatted strings are strings that contain placeholders for variables, which are replaced with the values of those variables at runtime.
#unformatted strings are strings that do not contain any placeholders for variables, and are treated as literal strings.

name = 'Khushi'
age = 26
print(f'My name is {name} and I am {age} years old') #formatted string use f in front of the string and use {} to insert the variable
print('My name is {} and I am {} years old'.format(name, age)) #unformatted string
print('My name is %s and I am %d years old' % (name, age)) #unformatted string
print('My name is {0} and I am {1} years old'.format(name, age)) #unformatted string
print('My name is' + name + ' and I am ' + str(age) + ' years old') #unformatted string

#input and output in python
input("How what is your age?") #input function takes input from the user and returns it as a string
age = int(input("What is your age?")) #input function takes input from the user and returns it as an integer
print("Your age is " + str(age)) #print function prints the output to the console

#operators in python
#Arithmetic operators: +, -, *, /, % (Modulus), ** (Power), // (Floor Division)
#Comparison operators: ==, !=, >, <, >=, <=
#Logical operators: and, or, not

#floor division operator (//) returns the largest integer less than or equal to the division result, while the modulus operator (%) returns the remainder of the division.  
a= 10
b= 3
print(a/b) #division
print(a//b) #floor division
print(a%b) #modulus
print(a**b) #power

#compound assignment operators: +=, -=, *=, /=, %=, **=, //=
a= 10
a+= 5 #a = a + 5
print(a)

#comparison operators: ==, !=, >, <, >=, <= They only provide a boolean value True or False
a= 10
b= 5
print(a==b) #False
print(a!=b) #True
print(a>b) #True
print(a<b) #False
print(a>=b) #True
print(a<=b) #False

#companrison operators can be used to compare strings as well. The comparison is done based on the ASCII value of the characters in the string.
a= 'Khushi'
b= 'Babbar'
print(a==b) #False
print(a!=b) #True
print(a>b) #True
print(a<b) #False
print(a>=b) #True
print(a<=b) #False

#print("A">34)  This will show and error because we cannot compare a string with an integer. We can only compare strings with strings.

#logical operators: and, or, not
a= True
b= False
print(a and b) #False
print(a or b) #True
print(not a) #False

#logical operators can also be used with comparison operators to form complex conditions. 
# Example:
a = 2  
b = 8
if a>5 and b<10: 
    print("Condition is True") 
else: 
    print("Condition is False")

#conditional statements in python
# if, elif, else
#Three statements in python are used to perform different actions based on different conditions.
#if -Execute a block of code if a condition is true
#if-else - Execute a block of code if a condition is true, and another block of code if the condition is false
#if-elif-else - Execute a block of code if a condition is true, another block of code if another condition is true, and another block of code if all conditions are false

#example of if-elif-else statement
if a>5:
    print("a is greater than 5")
elif a==5:
    print("a is equal to 5")
else:
    print("a is less than 5")

#loops in python : 2 types of loops in python - while loop and for loop
#while loop - Execute a block of code as long as a condition is true
#for loop - Execute a block of code a specific number of times

#Range function in python
#The range() function is used to generate a sequence of numbers. 
# It can take one, two, or three arguments. 
# The first argument is the starting number, 
# The second argument is the ending number (exclusive), 
# and the third argument is the step size. 
# If only one argument is provided, it is taken as the ending number, and the starting number defaults to 0. 
# If two arguments are provided, they are taken as the starting and ending numbers, and the step size defaults to 1.

#range(start,stop,step)  #start is inclusive and stop is exclusive
a = range(1,10,2) #start=1, stop=10, step=2 
# Important : only giving one argument will take it as stop and start will be 0 and step will be 1
print(a) #range(1, 10, 2)

for i in range(5):  #0 to 4 i is the variable that will take the value of each number in the range
    print(i)

#forloop in reverse order
for i in range(5,0,-1):  #5 to 1
    print(i)

#print a table of 5
for i in range(5,51,5):
    print(i)

n = int(input("Enter a number to print its table: "))
for i in range(n,(n*10)+1,n):
    print(i)

#forloop on strings
#there are 2 ways to iterate over a string in python.
# 1. using index values
# 2. using for loop directly on the string

# Example of iterating over a string using index values
name = "Khushi"
for i in range(len(name)):
    print(name[i])  #print each character in the string

# Example of iterating over a string using for loop directly
name = "Khushi"
for i in name:
    print(i)  #print each character in the string

for i in range(6):
    print(name[i])

for i in range(len(name)): # len() function returns the length of the string
    print(name[i])

#break and continue statements in python
#break statement is used to exit a loop prematurely, 
# while continue statement is used to skip the current iteration of a loop and move on to the next iteration.

#else statement in loops is used to execute a block of code when the loop is finished executing normally,
#IMP : if break will work then else will not work and if break will not work then else will work.

