# Structing the data is known as Data structures. 
# Data structures are used to store and organize data in a way that allows for efficient access and modification. 
# They are essential for managing large amounts of data and for implementing algorithms that operate on that data. 

# There are 4 Types of data structures in python:
# 1. List: A list is a collection of items that are ordered and changeable.
# 2. Tuple: A tuple is a collection of items that are ordered and unchangeable.
# 3. Set: A set is a collection of unique items that are unordered and unindexed.
# 4. Dictionary: A dictionary is a collection of key-value pairs that are unordered and changeable.

# Custom data structures can also be created using classes in python. Classes are used to create objects that have attributes and methods.

#List Keywords:
# Mutable means that the values of the list can be changed after it is created.
# Duplicate values are allowed in a list.
# Ordered means that the items in the list have a defined order, and that order will not change unless you explicitly change it.
# Hetrogeneous means that the items in the list can be of different data types.

 #syntax of list:
a = [1, 2, 3, 4, 5, 5, 4, 6.5, True, print("Hello, World!") ] 
print(a)

#list can have slicing [Start: Stop: Step] indexing starts at 0 and negative indexing starts at -1
print(a[0]) # Access the first element of the list

print(a[-1]) # Access the last element of the list

print(a[0:5]) # Slice the list from index 0 to 4

#list traversing and methods
#list traversing is the process of accessing each element of the list one by one.

for i in range(len(a)):
    print(a[i]) # Access each element of the list using indexing

#2nd way of traversing the list is using for loop
for i in a:
    print(i) # Access each element of the list using for loop

#Difference between functions and methods in python:
# Methods are the functions that are associated with a specific object and are called on that object. 
# They are defined within the class of the object and can access the attributes of the object.

print(dir(list))

#help(list)

help(list.append)  #Append object to the end of the list.

a.append(7)
print(a)

a[0] = 'Khushi' #Change the value of the first element of the list -- This means mutability

#Print all the postivie and then negtive numbers from the list
numbers = [1, -2, 3, -4, 5, -6]

for i in numbers:
    if i > 0:
        print(i) # Print all the positive numbers from the list

for i in numbers:
    if i < 0:
        print(i) # Print all the negative numbers from the list

#Mean of List elements?

total = sum(numbers)
mean = total/len(numbers)
print("Mean:", mean)

#Find the greatest element and print its index too?

#first way
largest = numbers[0]
for i in numbers:
    if i>largest:
        largest = i
print("Greatest element is:", largest)

#second way
largest = numbers[0]
for i in range(len(numbers)):
    if(numbers[i]> largest):
        largest = numbers[i]
        index = i
print("Greatest element is:", largest)
print("Index of greatest element is:", index)

#Find the second greatest element?

largest = numbers[0]
second_largest = numbers[0]
for i in numbers:
    if i>largest:
        second_largest = largest
        largest = i
    elif i>second_largest and i!=largest: #important to check if the current element is not equal to the largest element, otherwise it will give the same value as largest
        second_largest = i

print("Second greatest element is:", second_largest)

#Check if List is sorted or not.

check = True 
for i in range(len(numbers)-1):  #because we are comparing the current element with the next element, we need to go till len(numbers)-1
    if numbers [i]>numbers[i+1]:
        check = False
        break
print ("List is sorted:", check)




