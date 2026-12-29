list1 = [1,2,3]
list2 = [10,20,30]

[(1,10), (2,20), (3,30)] # this is a tuple and list where tuple is the parenthesis and it has the list and price in a tuple

# we can use zip to combine lists
print(list(zip(list1, list2))) # combines lists into tuples we must convert to list
# when using the zip function, it automatically puts them inbetween so the first value of l1 goes with the first value of l2 

# we can also pass strings too
print(list(zip("abc", "123")))

# when we stack something what ever goes in first comes out last and what goes last comes out first just like stacking something in real life
browingsession = []
browingsession.append(1)
browingsession.append(2)
browingsession.append(3)
print(browingsession) # this will give [1,2,3] 

# we can remove the last thing like a satck the last thing that went in by usint the .pop funion
browingsession.pop()
print(browingsession)

# to check if a stack is empty we use the not operator for example in an if statement
if not browingsession:
    print("empty")
else:
    print("not empty")

# in python there is also stuff like a queue which also resembles a real waitlist with the first in first out rule
# while the pop funtion and stacks removve items from teh end when we use a queue we remove from the front
# when we have a lot of items in a queue we remove from the front it can use a lot of time and memory so we use deque from collections
# first we need to get deque
from collections import deque
queue = deque([])
# deque is just like a list so we can add things to the bakc using the append funtion just like a list
queue.append(1)
queue.append(2)
queue.append(3)
# to remove an item from the front we use popleft
queue.popleft()
print(queue) # this will print 2 and 3 because we used popleft to remove the first item