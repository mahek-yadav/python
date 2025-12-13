import math
print(math.pi)
print(math.sqrt(25))
print(math.pow(2,3))
print(math.factorial(5))
print(math.ceil(4.2))
print(math.floor(4.7))
print(math.gcd(12,15))
print(math.sin(math.pi/2))
print(math.isqrt(17))


import datetime
now = datetime.datetime.now()#gets current date and time
print(now)
today = datetime.date.today()#gets current date
print(today)
d=datetime.date(2025,12,1)#creates a date object
print(d)
print(d.strftime("%m/%d/%Y"))

import random
print(random.random())# generates a random float between 0.0 to 1.0
print(random.randint(1,10))# generates a random integer between 1 to 10 (both inclusive)
print(random.choice(['apple','banana','cherry']))# randomly selects an element from the given list
lst=[1,2,3,4,5]
random.shuffle(lst)# shuffles the elements of the given list in place
print(lst)
print(random.sample(range(1,50),6))# generates a list of 6 unique random numbers between 1 to 49 

import mymodule
mymodule.greetings("Alice")

import mymodule
a= mymodule.person1["age"]
print(a)

import mymodule as mm
a=mm.person1["city"]
print(a)

try:        # Code that might cause an error
    print(x)
except:     #Code that runs only if there’s an error
    print("An exception occurred.")

finally:   #This runs always — whether there was an error or not.
    print("Execution completed.")    

try:
    print("Hello")   
except:
    print("An exception occurred.")
else:    #This runs only if there were no errors
    print("No exceptions occurred.") 

try:
    num = int(input("Enter a number: "))
    result = 10 / num
    print("Result is:", result)
except ZeroDivisionError:
    print("You can’t divide by zero!")
except ValueError:
    print("That’s not a number!")
finally:
    print("Program finished.")

try:
    f=open("demofile.txt","w")
    try:
        f.write("Hi I am Mahek")
    except:
        print("Error while writing to the file")
    finally:
        f.close()
except:
    print("Error while opening the file")
f=open("demofile.txt","r")
print(f.read())

import mymath
a= int(input("Enter a number to square: "))
mymath.square(a)
b= int(input("enter a no to check even odd"))
mymath.even_odd(b)


x=-1
if x<0:
    raise Exception("Sorry, no numbers below zero")


try:
    raise NameError("Variable not defined properly") #raise NameError("...") creates a NameError intentionally.
except NameError as e:     #The except NameError block catches it and prints a message.
    print("Caught an exception:", e)


name = ""
try:
    if name == "":
        raise NameError("Name cannot be empty!")
    print("Hello", name)
except NameError as e:
    print("Error:", e)

x="hello"
if not type(x) is int:
    raise TypeError("Only integers are allowed")

def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    elif age > 120:
        raise ValueError("Age seems unrealistic")
    else:
        print("Valid age:", age)


g=open("/Users/mahekyadav/data.txt")
print(g.read())
    
f=open("/Users/mahekyadav/demofile.txt")
print(f.read())

with open("demofile.txt") as f: # "with" block automatically closes the file (no need to call f.close()).
    print(f.read())

f=open("demofile.txt")
print(f.readline())
f.close()

with open("data.txt") as f:
    print(f.read(6))

with open("data.txt","w") as f:
    f.write("Woops! I have deleted the content!")

#open and read the file after the writing
with open("data.txt") as f:
    print(f.read())

with open("data.txt","a") as f:
    f.write("\nNow the file has more content!")

f= open("myfile.txt","x") #creates a file

import os
os.remove("myfile.txt") #deletes the file 
os.rmdir("myfolder")#deletes the folder
os.mkdir("myfolder") #creates a folder
os.rename("demofile.txt","data.txt")#renames the file
os.rename("myfolder","newfolder")#renames the folder
print(os.getcwd()) #prints the current working directory
os.listdir() #lists all files and folders in the current directory
os.path.exists("data.txt")#checks if the file exists
