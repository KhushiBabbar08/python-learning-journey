# For Tuples Use the () parentheses. 
# Tuples are immutable, meaning they cannot be changed after creation. 
# They can contain elements of different data types and are often used to group related data together.

#Duplicate values are allowed in a tuple.
#Tuples are ordered, meaning that the order of the elements is preserved. We can use index
# Tuples are hetrogenous in nature

#Traverse same as list
#Tuples are like of strings

a = (1,2,5,5,5,True,False,print())

#There are only 2 methods used in tuples
#index and Count

print(a.index(5)) #Print the index of first occurence of 5

print(a.count(5)) #Return the number of occurences of 5


#Tuple unpacking

a,b,c,d = (1,2,3,4);
print(a)
print(b)

m = (1)
print(type(m)) #It is an integer

m = (1,)
print(type(m)) #It is a tuple
