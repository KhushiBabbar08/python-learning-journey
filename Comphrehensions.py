# ===========================================================================
# TOPIC: COMPREHENSIONS (list, dict and set)
# ===========================================================================
# BRIEF:
#   - A short, one-line way to build a list / dict / set from an iterable.
#   - List:  [expression for item in iterable if condition]
#   - Dict:  {key: value for item in iterable if condition}
#   - Set:   {expression for item in iterable if condition}   (duplicates removed)
#   - Replaces the "for loop + if + append/assign" pattern.
#
# EXAMPLES (below):
#   [i for i in range(1, 21) if i % 2 == 0]        -> [2, 4, 6, ..., 20]
#   {i: i**2 for i in range(1, 21) if i % 2 != 0}  -> {1: 1, 3: 9, 5: 25, ...}
#   {x*x for x in range(10) if x % 2 == 0}         -> {0, 4, 16, 36, 64}
# ===========================================================================

#Comprehensions provide a short and efficient way to create lists, dictionaries, and sets using a single line of code.
#Benefical for loops and If-Else statements

#create list of even numbers from 1 to 20

l =[]
for i in range(1, 21):
    if i % 2 == 0:
        l.append(i) 

#print(l)

#Write in a single line
#Jisko append krna hai usko sabse aage likhna hai 

lm = [i for i in range(1,21) if i%2 == 0]

print(lm)

#Dicitonary Comphrenshions

#i is the key and i**2 is the value(Contains power)

newdict = { i : i**2 for i in range(1,21) if i%2 !=0 }
print(newdict)

#Set Comphrehensions : Sabkuch same rhega but elements ki uniquness add ho jaigi

unique_squares =  { x*x for  x in range(10) if (x%2) == 0}
print(unique_squares)

#addition() is not a comprehension. It is imported by Modules&Packages.py to demo modules.
def addition(a,b):
    return a+b
