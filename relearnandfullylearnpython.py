#r(10 > 3) 
#r(10>=3)
#r(10<=3)
def r(s):
    print(s)

def add(a,b):
    print(a+b)
def clc():
    born=input("What year were you born? ")
    age=2026-int(born)
    return age 
v = clc()
if v > 40:
    r("You are old")
elif v >= 18:
    r("You are between 18 and 40")
else:
    r("You are young")
