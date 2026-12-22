# Notes and testing stuff in the unit 3 of code with mosh python course
# you can use triple quotes for multi-line strings or writing or formatting full paragraphs or email and other stuff
#this funtion is just used for replacing r
def r(s):
    print(s)

message = """Welcome to the login terminal,

Please enter your username and password to access the system. If you are a new user, please register first."""

# the len() built-in function returns the number of characters in a string, including spaces and punctuation.
r(len("Hello, World!"))
r(len(message))  
# we can put a variable or string then after that square brackets and put the index number of the character we want to access in that string
r(message[0])  # rs the first character of the string
# using a negative index will count from the end of the string, with -1 being the last character
r(message[-1])  # rs the last character of the string
# to return a start index and an end index in len we can use colon such as[start:end] and it will return the characters from the start to the end
r("My name is Saqib"[0:3]) #does not include the end index character
# if we have a string with a double quote in it we can use single quotes to define the string and vice versa or we can use escape characters such
# as backslash\
course = 'Python is a "programming" language'
course2 = "Python is a \"programming\" language"
# \n is used to create a new line so when we put it in the middle of a string it will break the string into two lines
r("Hello\nWorld")
# with formatted strings we use f"{}"
# we can put anything in the curly braces such as variables, expressions, or even function calls
name = "Saqib"
age = 12
r(f"My name is {name} and I am {age} years old.")
# the round funtion rounds a number to the nearest integer or to a specified number of decimal places
r(round(3.14159))  # rounds to the nearest integer
r(round(3.14159, 2))  # rounds to 2 decimal places
#abs returns the absolute value of a number
r(abs(-5))  # returns 5
# there is a math module that has many useful functions and we have to import it to use it and use it as math.function_name() 
import math
print(math.ceil(3.2)) # you are not expected to know what ceil does in math but we just used it to use it as an example of a module and how to use it
# you can go to https://docs.python.org/3/library/math.html or search for "python math module" to see all the functions in the math module 
