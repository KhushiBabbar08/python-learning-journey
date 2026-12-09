
# To create a set use curly braces 

# s = {} -> This is a dictionary

# Sets are mutable -> We can change the values.
# Sets can not have duplicate, they all must be unique
# Sets are unordered and you can not access them through index values.
# Sets are semi-heterogenous -> It can store data types like strings, numbers, tuples but not everything.
# It Can not contain list and dictonaries.

s = {1,2,2}
print(s) #O/P {1, 2}

#Set have Methods

s.add(4);
s.remove(2);

print(s);

#Sets can perform -> union, intersection, difference & symmetric_difference
a = {1,2,3}
b = {2,3,4}

unionset = a.union(b) 
us = a|b 
print(unionset)

#There are always two ways to perform on set :
# | -> Used for Union
# & -> Used for Intersection
# - -> Used for Difference 
# ^ -> used for Symmetric difference (Means common part ko hatana)








