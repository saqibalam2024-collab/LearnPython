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
# for review in a list if you use parenthesis instead of square brackets you will get a tuple instead of a list
