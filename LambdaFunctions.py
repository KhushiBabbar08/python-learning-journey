# ===========================================================================
# TOPIC: LAMBDA FUNCTIONS (anonymous functions)
# ===========================================================================
# BRIEF:
#   - A lambda is a small, unnamed function written as ONE expression.
#   - Syntax:  lambda arguments : expression   (the result is returned automatically)
#   - Good for short, throw-away functions, e.g. inside map(), filter() or sorted(key=...).
#   - Use a normal def function when the logic needs more than one expression.
#
# EXAMPLES (below):
#   sum = lambda a, b: a + b                           -> sum(4, 6) = 10
#   check = lambda a: "even" if a % 2 == 0 else "odd"  -> check(12) = "even"
# ===========================================================================

#A lambda function in Python is a small, anonymous function (a function without a name) that can be written in a single line.

def addition(a,b):
    print(f"{a+b}")

#addition(7,13)

#Addition using lambda function
 
sum = lambda a,b : a+b # Assign the lambda to a name so it can be reused. (Here 'sum' hides the built-in sum; 'add' would be safer)
print(sum(4,6))   #prints 10

#Check the number is even or odd

check = lambda a : "even" if a%2 == 0 else "odd"
print(check(12))   #prints even
