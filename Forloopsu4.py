for number in range(3):
    print("Attempt")
# we can use the break statement to exit the loop early
# we can have an if statement inside the loop to conditionally break
succesfull = True
for number in range(3):
    print("Attempt")
    if succesfull:
        print("Success!")
        break
# if succesfull is false, we can use a esle statement to make sure that if the loop doesn't break the else statement runs
succesfull = False
for number in range(3):
    print("Attempt")
    if succesfull:
        print("Success!")
        break
else: #this is the ele statement where if the loop is unsucsessful the else statement runs
    print("Attempt unsuccesfull") #in this case since attemp happens 3 times but succesfull is False it prints attempt 3 times but then prints attemp unsuccesfull
# with nested loops we can put a loop in a loop like below
for x in range(3):
    for y in range(3):
        print(f"Hello Saqib")
# the funtion range is iterable so we can iterate over it and so are strings
for x in "Python": # the variable x holds the value of 1 character in the string python
    print(x)
for x in [1,2,3,4]: # the square brackets indecates the start of a list so each value of x is one value in the list
    print(x)
# while loops do something as long as it is true
number = 100
while number>0:
    print(number)
    number = number // 2
for u in range(1,10):
    print(u)
