fname = input("What is your first name ")
lname = input("What is your last name ")
def hello(fname,  lname):
    print("What's up", fname , lname)
secretcode = input("")
hello(fname , lname)
def secret(secretcode):
    if secretcode == "admin20":
        q = input("You have entered restricted acsess would you like to add anything? ")
        if q == "y":
            input('What would you like to store? ')
secret(secretcode)
def logout():
        sss = input("welcome to saqib operating sys ")
        if sss == "hello":
             hello(fname , lname)
        else:
            logout()
logout()
