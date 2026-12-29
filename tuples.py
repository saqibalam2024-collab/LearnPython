# this is all about tuples
# tuples are unchanghable lists
# they are like lists but can't be changed after creation
my_tuple = (1,2,3)
# with tuple we can also remove the parnethesis and just have the values
my_tuple = 1,2,3
print(my_tuple)
# side note with tuples if you have one item that is a single value you need a comma so that python doesn't think it's just a value
# we can convert a list to a tuple using the tuple funtion
my_list = [1,2,3,4,5]
my_tuple2 = tuple(my_list)
print(my_tuple2)
# side note anything that is iterable can be converted to a tuple like strings
# similar to lists we can get a range or specific items 
print(my_tuple2[2:5])

