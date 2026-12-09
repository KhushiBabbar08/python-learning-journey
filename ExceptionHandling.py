
# try, except, else, finally, raise

try:
    print(10/0)
except Exception as e:
    print("Error Occured",e)
else:
    print("Either Except will run or else block")
finally:
    print("Finally will run no matter what!")

#Raise manually throws an error
#raise ValueError("Welcome to the Club!")