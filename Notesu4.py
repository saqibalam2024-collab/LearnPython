# we use if for conditions
# we use elif for multiple conditions and else for the last condition if all the previous conditions are false
# we use else if none of the statements are true
temp =  input("What is the tempreture ")
temp = int(temp)
if temp > 70: #if statement
    print("It's hot")
elif 40 < temp < 70: #elif statement
    print("It's chilly")
else: #else statement
    print("It's cold")
# we can make it so that if the tempreture is in one of those choice brackets we can just run the variable like this
temp =  input("What is the tempreture ")
temp = int(temp)
if temp > 70: #if statement
    weather = "It's hot"
elif 40 < temp < 70: #elif statement
    weather = "It's chilly"
else: #else statement
    weather = "It's cold"
# we can use ternary operators to make it more clean such as
weather = "It's hot" if temp > 70 else ("It's chilly" if temp > 40 else "It's cold")
print(weather)
print("It's hot" if temp > 70 else ("It's chilly" if temp > 40 else "It's cold"))
# more logical operators are and, or, not
# we can use them anywhere
# the and operator works if both conditions are met
#bank software
high_income = False #switch this to experiment
Good_credit = True  #switch this to experiment
student = False #switch this to experiment
if high_income and Good_credit: # you can also put if -high_income and good_credit is True-
     print("Eligible for loan") # This is the and operator -line 30 not 31-
# the or operator happens if 1 or the other conditions or both conditions are met
if high_income or Good_credit:
    print("Partially elegible for loan")
# the not operator works or happens when a condition isn't met
if not high_income:
    print("Intrest is highter")
if high_income and student and not Good_credit: # the second condition only happens if the first condition is met
    print("Intrest is 2.99%")

# if we have the code with chaining operators we can do this
# age must be atleast 18 and a maximum of 30
age = 22
if age >= 18 and age <=30: #orgiginal
    print("eligeble")

if age >=18<=30: #chained operators make it simpler and cleaner 
    print("eligeble")
for number in range(3):
    print("attempt",number)
# when you run the code in the loop you get attempt 0 attempt 1 attempt 2 this is because there is attempt then for the amount that you run it for number gets a higher value
# there is the type funtion that returns the data type of a variable such as integer, string, float, etc.
print(type(1)) 
print(type("hello"))
print(type(3.14))
print(type(True))
