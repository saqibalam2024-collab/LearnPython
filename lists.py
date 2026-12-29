# we use square brakets do define a list or sequence of items
[1,2,3,4,5,"hello"]
# list behave like anything else in python such as variables, we can even multiply them or put lists inside of them
[["hello"],["world"]] #this is called a matrix
zeros = [0] * 100 # this will create a list of 100 zeros
print(zeros)
# there is a built in list funtion
print("'" \
"" \
"" \
"" \
"" \
"'") #that was just there to put a break between the lists
print(list(range(20))) # this will print numbers 1-20 
# example stuff
ex = [1,2,3,4,5]
print(ex[0]) # this will print the first item in the list
# similar to strings, we can use negative indexing to get the last item in the list
print(ex[-1]) # this will print the last item in the list
# also using square brackets we can modify lists
ex[1] = 1.1
print(ex[1])
# nice example
nu = [1,2,3]
first = nu[0]
second = nu[1]
third = nu[2]
print(first,second,third) # this will print 1 2 3
# there is a cleaner way to do this called list unpacking
first,second,third = nu
# the number of items in the list unpack should be equal to the number of items in the list
print(first,second,third)
# quick review of stuff
list1 = [1,2,3]
for item in list1:
    print(item) # this will print 1 2 3
# we can use the enumerate function to get the index of the item in the list and to get a tuple 
for index, item in enumerate(list1):
    print(index, item) # this will print 0 1, 1 2, 2 3 
# everything in python is a funtion
nu.append(4) # this will add 4 to the end of the list
# the append funtion adds things to the end of a list
# the insert funtion requirest a index then a value to replace it with
nu.insert(0,"Hi")
print(nu[0]) # this will print "Hi"
# the pop funtion removes the last item in the list or if you give it an index it will remove that item from the list
nu.pop(3) # this will remove the 3rd item in the list
print(nu) # this will print [Hi, 1, 2, 4]
# we can use the index fun to find the index of an item
print(nu.index(2)) # this will print 2 because 2 is at index 2
print(nu.index("Hi")) # we can find index of "Hi" by passing a string inside of the index
# the in operator checks to see if the value is in the list
print(2 in nu) # this will print True
print("Hi" in nu) # this will print True
if 2 in nu:
    print("2 is in nu")
else:
    print("2 not in nu")
# the .count fun counts how many times an item appears
print(nu.count(2)) # this will print 1 because 2 appears once
# the .sort funtion sorts the numbers from least to greatest
testnu=[31,24,56,12]
testnu.sort()
print(testnu)
# we can use the sorted funtion no . but sorted to create a new temp list that has them sorted
print(sorted(testnu))# we have to put it as print() then sorted because sorted creates a temp list
# if we have multiple items in a list and we need to sort this we can do this (it doesnt work)
multipleitems = [
    ("Product 1", 10),
    ("Product2", 9),
    ("Product3", 12),
]
multipleitems.sort()
#print(multipleitems) # there is an error because python doesn't know how to sort it and we made it a text so we don't get a error
# in situations like this we can define a funtion to fix it
def sort_item(multipleitems):
    return multipleitems[1]

multipleitems.sort(key=sort_item) # we need the key so that python knows that it is a keyword argument and there is no parentheses in sort_items
print(multipleitems)
# we can use a lambda function instead of defining a separate function
# the thing is that we skip the funtion and instide multipleitems.sort(key=lambda parameters:expression)
multipleitems.sort(key=lambda multipleitems: multipleitems[1])
print(multipleitems)



mitems = [
    ("Product1", 10),
    ("Product2", 9),
    ("Product3", 12),
]
prices = []

for item in mitems:
    prices.append(item[1])
print(prices) # this will return the list of prices
# instead of creating a a loop that appends each price we can use the map funtion
x=map(lambda mitem: mitems[1], mitems) # this will do the same thing but more efficiently do the same thing
for mitem in x:
    print(list(mitem))
items = [
    ("Product1", 10),
    ("Product2", 9),
    ("Product3", 12),
]


# we can use the filter funtion to filter items that are above 10 dollars
x = filter(lambda item: item[1] >= 10, items) # first argument is lambda to acually show a lambda funtion which does something and that is item with colon and item[1] shows that you want all the values of the second thing which is the price then if it is >= 10 we will return it and put items list so that it knows that it is going to search teh items list
print(list(x))

# with list comprehension we have square brackets that has [comprehension item then for item in list]
prices = [item[1] for item in items] # it prints all prices because it goes through each item, finds the price which is item 1 then does the iterable item in items
print(prices)
# it is better because we don't have colons and loops and messy stuff





