# ===========================================================================
# TOPIC: MAP() AND FILTER()
# ===========================================================================
# BRIEF:
#   - map(function, iterable)    -> applies the function to EVERY item.
#   - filter(function, iterable) -> keeps only the items for which the function returns True.
#   - Both return a lazy iterator (not a list), so wrap them with list(...) to see results.
#   - The function can be a lambda or a named def function.
#
# EXAMPLES (below):
#   map(lambda x: x*2, [1, 2, 3, 4, 5])          -> [2, 4, 6, 8, 10]
#   filter(keep even numbers, [7, 8, 2, 5, 9])   -> [8, 2]
#   map(double, filter(...)) chains both         -> [16, 4]
# ===========================================================================

# map() and filter() are built-in functions used to process elements of an iterable, such as a list or tuple, dictionaries, set

#Doubles the numbers in the list

a = [1,2,3,4,5]
def double(x):
    return x*2

result = map(lambda x :  x*2, a)

#result = map(double, a)   #same output, using the named function double() above

print(list(result))   #prints [2, 4, 6, 8, 10] #Result is an object so we can get it by converting it in the result

#Filter out the stuff , check each item by applying function over it
#Keep the item that i want to check.
#Filters works on true and false

#From a list take the even number and doubles them
#The result will come as an object and also filter function takes the function and iterable object

mylist = [7,8,2,5,9]
myresult = map(lambda x: x*2,list(filter(lambda x : True if x%2 ==0 else False, mylist)))
print("MyResult",list(myresult))   #prints: MyResult [16, 4]
