# we define funtions using def which is short for define then we put the name of the funtions followed by parenteses and a colon
# then we click enter to go to the second line and it indents and what we want the funtion to do we put it in the second line
def r():
    print('''Welcome user
    Enter username:
    Enter password:''')
# to call the funtion we just put the name of the funtion with the parenthesis
r()

# to get inputs we can put parameters in the parenthesis of the funtion
def s(x):
    print(x)
s("hello")

# we have 2 types of funtions one is the return value and the other is the perform a task
# with keword arguments we can make code more readable with the variable name with equal to the value
def increment(number,by):
    return number + by

print(increment(number=2,by=1)) # we made the code more readable
# in a funtion when we don't want to always have a default value in one of the parameters we can just give it one and when we add one later it substitutes the default one with a new one that we gave it
def increment(number,by=1):
    return number + by

print(increment(2)) # we get 3 here default because there is a default value of one

def increment(number,by=1):
    return number + by

print(increment(number=2,by=5)) # we get 7 because we override the default value with the new value

# with xargs if we have more things in the parenthesis when we call the funtion that the paramenters in the define funtion we can put a * or astrics in front of one variable there can't be more than one variable and that variable has to be plural
def multiply(*numbers):
    print(numbers)

multiply(2,3,4,5)
# xxargs
def saveuser(**user):
    print(user["id"]) 
saveuser(id=1,password=2)