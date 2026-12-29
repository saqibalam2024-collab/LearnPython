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
x,y=y,x
print("x",x)
print("y",y) 
# it does the same exact thing with 1 line of code and withought a 3rd variable