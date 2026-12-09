#For Creating a Dictionary
# Dictonaries contains Key - value pair.
#Mutable (Keys can not be changed but values can be changable)
#Keys work as index -> dictionary follows insertion order
#Heterogenous in nature : It can store different types of keys and values like integers, strings, lists

d = {}

d  = {10:"Hello",20:56}

print(d[10])

d.update({50:500})
d[70] = 800
print(d)

del d[20] #deleting
print(d)

#iterate in dictonary

for i in d: #d.values() or d.keys()
    print(d[i])

# d.clear() 

#Deep copy & shallow copy

b = d.copy() # Shallow Copy

print(d.items())

l = [1,1,1,2,2,3,3,3]
n = {}
for i in l:
    if i in n.keys():
        n[i] += 1
    else:
        n[i] = 1

print(n)
         
