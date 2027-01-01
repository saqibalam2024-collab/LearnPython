x=10
y=11
# to swap 2 variables you need a third one that could be temperary
a=x # we have copied x to a
x=y # we copied y to x
y=a 
print("x",x)
print("y",y)
# we swapped the values of x and y


# We can do the same exact thing in 1 line of code withought a third or temp variable
x,y=y,x # side note this is a tuple swap
# what really happens is that x,y=(11,10) we don't need parenthesis because it's a tuple (we are unpacking it)
print("x",x)
print("y",y) 
# it does the same exact thing with 1 line of code and withought a 3rd variable


# arrays are good when we use large amounts of data that uses a lot of memory we replace lists with this only when we have long list
# we must first import it
from array import array
# the first input in the array funtion is the type code where you can find at this link https://docs.python.org/3/library/array.html Credit: Python docs
arr=array('i',[1,2,3])
arr.append(4)
print(arr)
# side note can only have one type of data in an array such as integers and the type code determines it


# sets are good for unique items or a collection without duplicates
numbers={1,1,2,3,4}
uniques = set(numbers)
print("sets is",uniques,"and it has no duplicates")

first = set(numbers)
second = {1,5}
print(first|second) # this is a union of sets which combines them in order with no duplicates
# if we put the & operator we get the intersection which is common items between both sets like which item appears in both sets
print(first&second)
# tge - sign does the opposite and shows items only in first set that are not in the secon set
print(first-second) 
# the symmetric difference shows items in either set but not both (we use the ^ operator)
print(first^second)
# Side Note: sets do not support indexing so we can't access items by position

# we use dictionaries for key-value pairs to map keys to values such as mapping a person to their age
t = {"a":1} # this puts the key a with value 1 and this is a dictionary
w = dict(x=1, y=2) # this is also a dictionary just remember that you must pass a keyword argument
print(t["a"]) # this is giving us the value of a key a in the dictionary t
# we can add a new point by having the dictionary name with a new key
t["b"]=2
print(t) # this added the key b value 2
# we can deleate a key
del t["a"] # the del removes the key
print(t)
values = []
for x in range(5):
    values.append(x*2)
# we can write that code more efficiently in one line
values = [x*2 for x in range(5)] # this is a list comprehension and what is happening is [expression for item in items or iterable] for each iteration we get the item item in items where items is an iterable and do something with it in an iterable
# the iterable is range(5) because it goes from 0 to 4 and iterates, the loop variable is x, and the expression is x*2 because we multiply each x by 2
values = {x: x*2 for x in range(5)} #this is a dict comprehension and a set
print(values)
# both sets and dict comprehension use similar syntax which is curly braces but sets us key:value pairs which use the colon and all that is a value under a name like shown in ln 47
# the x: x*2 means key is x and value is x*2
values = (x*2 for x in range(10))
for x in values:
    print(x)
# if you have a lot of items like range(1million) it will be slow and memory heavy generator objects are better because they are iterable and in each iteration it gererates one item at a time
# since we converted the brackets to parentheses it is a generator object now

# unpacking operator
altnum = [1,2,3]
print(*altnum) # putting * unpacks the list into just 1 2 3 instead of [1,2,3]
first2= [1,2]
second2 = [3]
combine = [*first2, *second2]
# to combine dictionaries we use ** or 2 asterisks



# GO TO FILE QUESTION1.PY FOR THE FIRST EXERCISE