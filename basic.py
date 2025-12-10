# a=10
# print(type(a))
# b=5.5
# print(type(b))

# a=None
# print(type(a))

# firstname="Mahek"
# lastname="Yadav"
# print(f"my name is {firstname} {lastname}")

# d='c'
# print(type(d))
# e="c"
# print(type(e))

# f='String'
# print(type(f))
# g="String"
# print(type(g))

# z=3+5j
# print(type(z))

# a=5
# b=3.5
# c='hey'
# e=True
# l =[1,2,3]
# t=(1,2,3)
# d={'name':'mahek','age':19}
# print(type(a),type(b),type(c),type(e),type(l),type(t),type(d))



# a=eval(input("Enter anything"))
# print('type of anything is',type(a))

# a=2
# b='hey'
# if type(a)==type(b):
#     print("same type")
# else:
#     print("different type")

  
# a = "10"
# print("Original value:", a)
# print("Type:", type(a))
# print()

# b = int(a)
# print("After converting to int:", b)
# print("Type:", type(b))
# print()

# c = float(b)
# print("After converting to float:", c)
# print("Type:", type(c))
# print()
    
# h = bool(0)
# print("Converting 0 to bool:", h)
# print("Type:", type(h))

# a=int(input("Enter first number: "))
# b=int(input("Enter second number: "))
# print("Sum:", a+b)
# print("Difference:", a-b)
# print("Product:", a*b)
# print("Division:", a/b)
# print("Floor Division:", a//b)
# print("Remainder:", a%b)
# print("Exponentiation:", a**b)

# import random
# def get_numbers():
#    return random.randint(1,20), random.randint(1,20)
# a,b=get_numbers()
# print("Sum:", a+b)
# a,b=get_numbers()
# print("Difference:", a-b)
# a,b=get_numbers()
# print("Product:", a*b)
# a,b=get_numbers()
# print("Division:", a/b)
# a,b=get_numbers()
# print("Floor Division:", a//b)
# a,b=get_numbers()
# print("Remainder:", a%b)
# a,b=get_numbers()
# print("Exponentiation:", a**b)

# a=int(input("Enter a number: "))
# a+=5
# print("sum:",a) #assignment operators cant be used inside print
# a-=3
# print("difference:",a)
# a*=2
# print("product:",a)
# a/=4
# print("division:",a)


# a=int(input("Enter a number: "))
# b=int(input("Enter another number: "))
# print(a==b)
# print(a!=b)
# print(a>b)
# print(a<b)
# print(a>=b)
# print(a<=b)

# #Logical operators
# a=int(input("Enter first number: "))
# b=int(input("Enter second number: "))
# a=bool(a) # any number other than zero is True and zero is false
# b=bool(b)
# print(a and b)
# print(a or b)
# print(not a)
# print(not b)
# print(not (a and b))
# print(not (a or b))

# a=[1,2,3]
# b=a
# c=[1,2,3]
# print(id(a)) #prints memory address of a
# print(id(b)) #prints memory address of b
# print(id(c)) #prints memory address of c
# print(a is b) #True because both a and b point to same object
# print(a is c) #False because a and c point to different objects even though they have same values
# print(a is not b) #False because a and b point to same object
# print(a is not c) #True because a and c point to different objects

# a="mahek"
# b="mahek"
# print(id(a))
# print(id(b))
# print(a is b) #True because of string interning both a and b point to same object
# print(a is not b) #False because both a and b point to same object

# a=[1,2,3]
# b=[1,2,3]
# print(a==b) #True because both have same values
# print(a is b) #False because they point to different objects

# #mutability and identity
# a=[1,2]
# b=a
# b.append(3)
# print(a) # [1,2,3] because lists are mutable and both a and b point to same object
# print(a is b) #True because both point to same object
# print(b) # [1,2,3] 

# fruits=["apple","banana","cherry","mango"]
# print(fruits[0])#apple
# print(fruits[2])#cherry.            #postive indexing starts from 0  (0,1,2,3.....)
# print(fruits[-1])#mango.           #negative indexing starts from -1 (...-4 ,-3,-2,-1)

# print(fruits[1:3])#['banana','cherry'] slicing
# print(fruits[:2])#['apple','banana']
# print(fruits[2:])#['cherry','mango']

# fruits=["apple","banana","cherry"]
# fruits[1]="kiwi" #modifying
# print(fruits)#['apple','kiwi','cherry']
# fruits[2]="banana"
# print(fruits)#['apple','kiwi','banana']

# fruits.insert(1,"orange") #inserting
# print(fruits)#['apple','orange','kiwi','banana']
# fruits.insert(3,"grape")
# print(fruits)#['apple','orange','kiwi','grape','banana']
# fruits.insert(5,"mango") 
# print(fruits)#['apple','orange','kiwi','grape','banana','mango']
# fruits.append("pineapple") #appending
# print(fruits)#['apple','orange','kiwi','grape','banana','mango','pineapple']

# fruits.remove("kiwi") #removing
# print(fruits)#['apple','orange','grape','banana','mango','pineapple']
# fruits.extend(["kiwi","watermelon"]) #extending
# print(fruits)

# fruits=['apple,'banana','cherry','mango]
# fruits.extend(['apple'])
# print(fruits)
# fruits.extend(['apple','banana'])
# print(fruits)

# # a=1
# # b=1
# # print(a is b)

# # fruits= ["apple","banana"]
# # new_fruits= fruits + ["cherry"]
# # print(new_fruits)
# # fruits += ["mango"]
# # print(fruits)
# # fruits.remove("banana")
# # print(fruits)

# # removed_fruits= fruits.pop(1)
# # print(removed_fruits)
# # print(fruits)

# # tuple and strings are immutable
# # list and dictionary(only values can be changed and not key) are mutable
# # list cannot be used as key in dictionary but tuple can be used
# # (1,) this is a tuple with one element
# # (1) this is an integer

# thistuple=("apple","banana","cherry")
# print(len(thistuple))

# a= ("apple","banana","cherry")
# b=('a','b','c')
# c= ('true','false')
# print(a)
# print(b)
# print(c)
# f=()
# print(type(f))
# g={}
# print(type(g))
# h={1,2,3}
# print(type(h))

# t=tuple([1,2,3]) # changing list to tuple
# print(type (t))
# t1= tuple(("abc"))
# print(type(t1))
# print(t1)
# t2 = tuple(("abc",))# add comma to make it a tuple with one element
# print(t2)

# tuple1=("apple","banana","cherry","orange","kiwi","melon","mango")
# print(tuple1[-4:-1])

# x=("apple","banana","cherry")
# y=list(x)
# y[1]="kiwi"
# x=tuple(y)
# print(x)

# x=("apple","banana","cherry")
# y=list(x)
# y.append("orange")
# print(y)

# t=("a","b","c") 
# x=list(t)
# x.extend(["d","e","g"])#if any operations happens with list list will update in its origional list  unlike string string makes a new updated string
# print(x)

# t=("a","b","c","d","e")
# (*x,y,z)=t
# print(*x)
# print(x)

# #frozen set is immutable
# fs = frozenset([1,2,3,4])
# cp= fs.copy()
# print(cp)
# print(fs)

# fs1 = frozenset([2,3])
# print(fs.difference(fs1))
# print(fs.intersection(fs1))
# print(fs.isdisjoint(fs1))
# print(fs.issubset(fs1))
# print(fs.issuperset(fs1))
# print(fs.union(fs1))

# thisdict={
#     "brand":"ford",
#     "model":"mustang",
#     "year":1964,
#     "year":2020
# }
# print(thisdict ["brand"])
# print(thisdict )# same key "year" is repeated only last value will be considered
# print(len(thisdict))

# thisdict1 ={
#     "brand":"ford",
#     "model":"mustang",
#     "year":1964,
#     "colors": ["red","white","blue"]
# }
# print(len(thisdict1))
# print(type(thisdict1))

# thisdict1 =dict(
#     brand="ford",
#     model="mustang",
#     year=1964,
#     colors=["red","white","blue"]
# )
# print(type(thisdict1))
# a=thisdict1["model"]
# print(a)
# x=thisdict1.get("model")
# print(x)
# y=thisdict1.keys()
# print(y)
# z=thisdict1.values()
# print(z)
# w=thisdict1.items()
# print(w)
# thisdict1["year"]=2020
# print(thisdict1)
# thisdict1["colour"]="black" #adding new key value pair
# print(thisdict1)

# age = 20
# if age >= 18:
#     print("You are an adult.")
# elif age >= 13:
#     print("You are a teenager.")
# else:
#     print("You are a child.")

# age = 20
# has_id = False
# if age>=18:
#     if has_id:
#         print("You are allowed to enter.")
#     else:
#         print("You need to show your ID.")
# else:
#     print("You are not allowed to enter.")

# age = 20
# is_member = True
# if age >= 18 and (is_member or age >= 21):
#     print("You are allowed to enter.")
# else:
#     print('Access denied.')

# for i in range(5):
#     print(i)

# count = 0
# while count < 5:
#     print(count)
#     count += 1

# for i in range (10):
#     if i == 4:
#         break
#     print(i)

# for num in range(2,10,3):
#     print(num)

# def greet(name):
#     print("Hello,",name)

# greet("Alice")

# def add(a, b):
#     return a + b

# result = add(3, 4)
# print("The sum is:", result)

# y = 20
# def show():
#     y=10
#     print(y)

# show()
# print(y)

# scores = [85, 90, 78, 92, 88]
# print(sorted(scores))

# for i in range(2,10,2):
#     if i==6:
#         break
#     print(i,end=" ")



    # Mini Project - print(), indentation rules, comments, variables, data types overview, input/output

# # Input Section
# name = input("Enter student name: ")
# rollno = input("Enter roll number: ")

# maths = int(input("Enter Maths marks: "))
# science = int(input("Enter Science marks: "))
# english = int(input("Enter English marks: "))

# # Processing Section
# total = maths + science + english
# average = total / 3

# if average >= 35:
#     result = "PASS"
# else:
#     result = "FAIL"

# # Output Section
# print("\n----- Student Report Card -----")
# print("Name : ", name)
# print("Roll No : ", rollno)
# print("Total : ", total)
# print("Average : ", round(average, 2)) # rounding to 2 decimal places
## format function: print(f"Average: {average:.2f}")" can also be used to round to 2 decimal places, and if we are using format function then print ke baad f likhna is compulsory
# print("Result : ", result)


# Mini Project 2 - Using int, float, bool, str, type conversion
# type() function, dynamic typing

# # Input Section
# product_name = input("Enter product name: ")
# price = float(input("Enter product price: "))
# quantity = int(input("Enter quantity: "))
# is_member = bool(int(input("Are you a member? (1 for Yes, 0 for No): ")))

# # Processing Section
# total_cost = price * quantity

# if is_member:
#     final_amount = total_cost * 0.9     # 10% discount for members
# else:
#     final_amount = total_cost

# # Output Section
# print("\n------ Shopping Bill ------")
# print("Product Name : ", product_name)
# print("Price : ", price)
# print("Quantity : ", quantity)
# print("Member : ", is_member)
# print("Total Cost : ", total_cost)
# print("Final Amount : ", final_amount)

# # Display data types
# print("\n------ Data Types ------")
# print("Type of product_name :", type(product_name))
# print("Type of price :", type(price))
# print("Type of quantity :", type(quantity))
# print("Type of is_member :", type(is_member))
# print("Type of final_amount :", type(final_amount))


# import math
# print(math.pi)
# print(math.sqrt(25))
# print(math.pow(2,3))
# print(math.factorial(5))
# print(math.ceil(4.2))
# print(math.floor(4.7))
# print(math.gcd(12,15))
# print(math.sin(math.pi/2))
# print(math.isqrt(17))

# import datetime
# now = datetime.datetime.now()#gets current date and time
# print(now)
# today = datetime.date.today()#gets current date
# print(today)
# d=datetime.date(2025,12,1)#creates a date object
# print(d)
# print(d.strftime("%m/%d/%Y"))

# import random
# print(random.random())# generates a random float between 0.0 to 1.0
# print(random.randint(1,10))# generates a random integer between 1 to 10 (both inclusive)
# print(random.choice(['apple','banana','cherry']))# randomly selects an element from the given list
# lst=[1,2,3,4,5]
# random.shuffle(lst)# shuffles the elements of the given list in place
# print(lst)
# print(random.sample(range(1,50),6))# generates a list of 6 unique random numbers between 1 to 49 

# import mymodule
# mymodule.greetings("Alice")

# import mymodule
# a= mymodule.person1["age"]
# print(a)

# import mymodule as mm
# a=mm.person1["city"]
# print(a)

# try:        # Code that might cause an error
#     print(x)
# except:     #Code that runs only if there’s an error
#     print("An exception occurred.")

# finally:   #This runs always — whether there was an error or not.
#     print("Execution completed.")    

# try:
#     print("Hello")   
# except:
#     print("An exception occurred.")
# else:    #This runs only if there were no errors
#     print("No exceptions occurred.") 

# try:
#     num = int(input("Enter a number: "))
#     result = 10 / num
#     print("Result is:", result)
# except ZeroDivisionError:
#     print("You can’t divide by zero!")
# except ValueError:
#     print("That’s not a number!")
# finally:
#     print("Program finished.")

# try:
#     f=open("demofile.txt","w")
#     try:
#         f.write("Hi I am Mahek")
#     except:
#         print("Error while writing to the file")
#     finally:
#         f.close()
# except:
#     print("Error while opening the file")
# f=open("demofile.txt","r")
# print(f.read())

# import mymath
# a= int(input("Enter a number to square: "))
# mymath.square(a)
# b= int(input("enter a no to check even odd"))
# mymath.even_odd(b)


# x=-1
# if x<0:
#     raise Exception("Sorry, no numbers below zero")


# try:
#     raise NameError("Variable not defined properly") #raise NameError("...") creates a NameError intentionally.
# except NameError as e:     #The except NameError block catches it and prints a message.
#     print("Caught an exception:", e)


# name = ""
# try:
#     if name == "":
#         raise NameError("Name cannot be empty!")
#     print("Hello", name)
# except NameError as e:
#     print("Error:", e)

# x="hello"
# if not type(x) is int:
#     raise TypeError("Only integers are allowed")

# def validate_age(age):
#     if age < 0:
#         raise ValueError("Age cannot be negative")
#     elif age > 120:
#         raise ValueError("Age seems unrealistic")
#     else:
#         print("Valid age:", age)


# g=open("/Users/mahekyadav/data.txt")
# print(g.read())
    
# f=open("/Users/mahekyadav/demofile.txt")
# print(f.read())

# with open("demofile.txt") as f: # "with" block automatically closes the file (no need to call f.close()).
#     print(f.read())

# f=open("demofile.txt")
# print(f.readline())
# f.close()

# with open("data.txt") as f:
#     print(f.read(6))

# with open("data.txt","w") as f:
#     f.write("Woops! I have deleted the content!")

# #open and read the file after the writing
# with open("data.txt") as f:
#     print(f.read())

# with open("data.txt","a") as f:
#     f.write("\nNow the file has more content!")

# f= open("myfile.txt","x") #creates a file

# import os
# os.remove("myfile.txt") #deletes the file 
# os.rmdir("myfolder")#deletes the folder
# os.mkdir("myfolder") #creates a folder
# os.rename("demofile.txt","data.txt")#renames the file
# os.rename("myfolder","newfolder")#renames the folder
# print(os.getcwd()) #prints the current working directory
# os.listdir() #lists all files and folders in the current directory
# os.path.exists("data.txt")#checks if the file exists


# square = lambda x: x * x # nameless function to square a number, to reduce code size
# print(square(5))

# nums = [1, 2, 3, 4, 5]
# result = list(map(lambda x: x * 2, nums)) # doubles each number in the list using map and lambda
# print(result)

# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_nums = list(filter(lambda x: x % 2 == 0, nums)) #
# print(even_nums)

# students = [('Alice', 85), ('bob', 92)]
# students.sort(key=lambda x: x[1], reverse=True) # sorts students by score in descending order
# print(students)
# # sort gives ascending order by default; reverse=True for descending and reverse = False for ascending

# username = "Hazel"
# password = "1234"

# logged_in = False

# def login_required(func): #Decorator: A function that takes another function and modifies or extends its behavior without changing its code.
#     def wrapper():#Wrapper: The inner function inside a decorator that actually runs the original function and adds the extra behavior.
#         global logged_in
#         if not logged_in:
#             username = input("Enter username: ")
#             password = input("Enter password: ")
#             if username == "Hazel" and password == "1234":
#                 logged_in = True
#                 print("Login successful!")
#                 func()
#             else:
#                 print("Invalid credentials. Access denied.")
#     return wrapper
# @login_required #username = "Hazel"
# password = "1234"

# logged_in = False

# def login_required(func): #Decorator: A function that takes another function and modifies or extends its behavior without changing its code.
#     def wrapper():#Wrapper: The inner function inside a decorator that actually runs the original function and adds the extra behavior.
#         global logged_in
#         if not logged_in:
#             username = input("Enter username: ")
#             password = input("Enter password: ")
#             if username == "Hazel" and password == "1234":
#                 logged_in = True
#                 print("Login successful!")
#                 func()
#             else:
#                 print("Invalid credentials. Access denied.")
#     return wrapper
# @login_required # it makes sure you are logged in before running greet().It adds a login gate to your function without changing greet()’s own code.
# def greet():
#     print('hello welcome to your profile!')
# greet()


# class Student:
#     name="".    # Attributes are variables that belong to a class
#     rollno=0
#     def display(self):# self is used to access the current instance of the class
#         print("Name:",self.name)
#         print("Roll No:",self.rollno)
# s1=Student()
# s1.display()
# s1.name="Mahek"
# s1.rollno=101
# s1.display()

# class Employee:
#     name=""
#     salary=0
#     department=""
#     def display(self):
#         print("Name:",self.name)
#         print("Salary:",self.salary)
#         print("Department:",self.department)
# e1=Employee()
# e1.name="Mahek"
# e1.salary=100000
# e1.department="HR"
# e1.display()

# class Employee:
#     name=input("Enter name:")
#     salary=int(input("Enter salary:"))
#     department=input("Enter department:")
#     def display(self):
#         print("Name:",self.name)
#         print("Salary:",self.salary)
#         print("Department:",self.department)
# e1=Employee()
# e1.display()

# class Student:
#     def __init__(self,name,rollno): #__init__ is a constructor that initializes the attributes of the class
#         self.name=name
#         self.rollno=rollno
#     def display(self):
#         print("Name:",self.name)
#         print("Roll No:",self.rollno)
# s1=Student("Mahek",101)
# s1.display()
# s2=Student("Hazel",102)
# s2.display()

# class Student:
#     college="ABC College" #class variable shared by all instances
#     def __init__(self,name):
#         self.name = name  #instance variable unique to each instance
# s1=Student("Mahek")
# s2=Student("Hazel")
# print(s1.college)
# print(s2.college)
# Student.college="XYZ College" #modifying class variable
# print(s1.college)
# print(s2.college)

# #Custom exceptions
# class InsufficientBalanceError(Exception):
#     def __init__(self):
#         super().__init__(
#             f"Insufficient Funds!!!"
#         )

# #ATM Account class
# class ATMAccount:
#     def __init__(self, balance):
#         self.balance = balance
#     def withdraw(self, amount):
#         if amount > self.balance:
#             raise InsufficientBalanceError()
#         self.balance -= amount
#         print(f"Rupees {amount} withdrawn successfully ")
#         print(f"Remaining balance: Rupees {self.balance}")

# #---------Usage---------  
# try:
#     account = ATMAccount(1000)  # Initial balance of 1000
#     account.withdraw(1500)      # Attempt to withdraw 1500
# except Exception as e:
#     print(e)
    
# class Student:
#     def __init__(self, name, age):   #when object is created init method (constructor) is called automatically
#         self.name = name
#         self.age = age

# s1 = Student("Mahek", 19)  #creating object s1 of class Student
# s2 = Student("Trisha", 20) #creating object s2 of class Student   
# print(s1.name, s1.age)  #accessing attributes of object s1
# print(s2.name, s2.age)  #accessing attributes of object s2
# print(s1)  #prints memory address of object s1 
# s1=Student("Mahek Yadav",19) #s1 now points to new object    

# class Student:
#     def __init__(self, name, roll,m1,m2,m3):
#         self.name = name
#         self.roll = roll
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
#         self.total=m1+m2+m3
#         self.average=self.total/3
#         self.show_report()

# #Display report card
#     def show_report(self):
#         print("\n----- Student Report Card -----")
#         print("Name : ", self.name)
#         print("Roll No : ", self.roll)
#         print("Marks : ", self.m1, self.m2, self.m3)
#         print("Total : ", self.total)
#         print("Average : ", round(self.average, 2)) # rounding to 2 decimal places

# #Taking input from user
# name=input("Enter student name: ")
# roll=int(input("Enter roll number: "))
# m1=int(input("Enter marks for subject 1: "))
# m2=int(input("Enter marks for subject 2: "))
# m3=int(input("Enter marks for subject 3: "))

        
# class Employee:
#     #Constructor
#     def __init__(self, emp_id,name):
#         self.emp_id = emp_id
#         self.name = name
#         self.attendance = 0.  #starts from 0 for each employee
#         self.mark_present()
#         self.show_details()
#         print("\n")

#     #Mark attendance
#     def mark_present(self):
#         self.attendance += 1
#         print(f"{self.name} marked present. Total : {self.attendance}")

#     #Display employee details
#     def show_details(self):
#         print("----- Employee Details -----")
#         print("Employee ID : ", self.emp_id)
#         print("Name : ", self.name)
#         print("Attendance : ", self.attendance)

# #Creating object of Employee class
# e1=Employee(101,"Mahek")
# e2=Employee(102,"Trisha")

# #Mark present
# e1.mark_present()
# e2.mark_present()

# #Taking input from user
# emp_id=int(input("Enter employee ID: "))
# name=input("Enter employee name: ")
# e1=Employee(emp_id,name)

#Inheritance
# class Person:
#     def __init__(self,name):
#         self.name=name

#     def show(self):
#         print("Name:", self.name)

# class Student(Person): #Student inherits from Person
#     def __init__(self,name,roll):
#         super().__init__(name)  # calling parent constructor
#         self.roll=roll
    
#     def display(self):
#         print("Roll no:",self.roll)

# s1=Student("Mahek",101)
# s1.show()
# s1.display()
# print("\n")
# p1=Person("Trisha")
# p1.show()
# # p1.display() ##Attribute error:'Person' object has no attribute 'display', display is defined in student class and not in parent class, parent class cant inherit from student class
    

# class Employee:
#     def __init__(self,name,emp_id):
#         self.name=name
#         self.emp_id = emp_id

#     def show_details(self):
#         print("Name:",self.name)
#         print("Employee ID:",self.emp_id)

# #Child class 1 - Manager
# class Manager(Employee):
#     def __init__(self,name,emp_id,team_size):
#         super().__init__(name,emp_id)
#         self.team_size= team_size

#     def show_manager_info(self):
#         print("Role:Manager")
#         print("Team size:",self.team_size)

# #Child class 2 - Developer
# class Developer(Employee):
#     def __init__(self,name,emp_id,programming_lang):
#         super().__init__(name,emp_id)
#         self.programming_lang=programming_lang

#     def show_developer_info(self):
#         print("Role:Developer")
#         print("Programming language", self.programming_lang)

# #Child class 3 -Intern
# class Intern(Employee):
#     def __init__(self,name,emp_id,duration_months):
#         super().__init__(name,emp_id)
#         self.duration = duration_months

#     def show_intern_info(self):
#         print("Role:Intern")
#         print("Internship duration",self.duration,"months")

# #DEMO: Creating objects of each class
# m1= Manager("Mahek",101,8)
# d1= Developer("Trisha",102,"Python")
# i1= Intern("Siya",103,6)

# #Displaying Information
# print("=== Manager details===")
# m1.show_details()
# m1.show_manager_info()

# print("=== Developer details===")
# d1.show_details()
# d1.show_developer_info()

# print("=== Intern details===")
# i1.show_details()
# i1.show_intern_info()
    


# class Employee:
#     def __init__(self,name,emp_id):
#         self.name=name
#         self.emp_id = emp_id

#     def show_details(self):
#         print("Name:",self.name)
#         print("Employee ID:",self.emp_id)

# #Child class 1 - Manager
# class Manager(Employee):
#     def __init__(self,name,emp_id,team_size):
#         super().__init__(name,emp_id)
#         self.team_size= team_size

#     def show_manager_info(self):
#         print("Role:Manager")
#         print("Team size:",self.team_size)

# #Child class 2 - Developer
# class Developer(Employee):
#     def __init__(self,name,emp_id,programming_lang):
#         super().__init__(name,emp_id)
#         self.programming_lang=programming_lang

#     def show_developer_info(self):
#         print("Role:Developer")
#         print("Programming language", self.programming_lang)

# #Child class 3 -Intern
# class Intern(Employee):
#     def __init__(self,name,emp_id,duration_months):
#         super().__init__(name,emp_id)
#         self.duration = duration_months

#     def show_intern_info(self):
#         print("Role:Intern")
#         print("Internship duration",self.duration,"months")
   
# print("Choose Employee Type:")  
# print("1.Manager")
# print("2.Developer")
# print("3.Intern")
# choice = int(input("Enter your choice(1-3):"))
# name= input("Enter employee name:")
# emp_id = input("Enter employee ID")
# if choice == 1:
#     team_size = int(input("Enter team size:"))
#     emp= Manager(name, emp_id, team_size)
# elif choice == 2:
#     lang = input("Enter programming language:")
#     emp= Developer(name, emp_id, lang)
# elif choice == 3:
#     duration = int(input("Enter internship duration (months):"))
#     emp= Intern(name, emp_id, duration)
# else:
#     print("Invalid choice")
#     exit()

# print("\n=== EMPLOYEE DETAILS===")
# emp.show_details()
# if choice == 1:
#     emp.show_manager_info()
# elif choice == 2:
#     emp.show_developer_info()
# elif choice == 3:
#     emp.show_intern_info()


# class Employee:
#     def __init__(self,name,emp_id):
#         self.name=name
#         self.emp_id = emp_id

#     def show_details(self):
#         print("Name:",self.name)
#         print("Employee ID:",self.emp_id)

# #Child class 1 - Manager
# class Manager(Employee):
#     def __init__(self,name,emp_id,team_size):
#         super().__init__(name,emp_id)
#         self.team_size= team_size

#     def show_manager_info(self):
#         print("Role:Manager")
#         print("Team size:",self.team_size)

# #Child class 2 - Developer
# class Developer(Employee):
#     def __init__(self,name,emp_id,programming_lang):
#         super().__init__(name,emp_id)
#         self.programming_lang=programming_lang

#     def show_developer_info(self):
#         print("Role:Developer")
#         print("Programming language", self.programming_lang)

# #Child class 3 -Intern
# class Intern(Employee):
#     def __init__(self,name,emp_id,duration_months):
#         super().__init__(name,emp_id)
#         self.duration = duration_months

#     def show_intern_info(self):
#         print("Role:Intern")
#         print("Internship duration",self.duration,"months")
# while True:
#     m1=input("Enter you name : ")
#     m2=int(input("Enter your employee code : "))
#     print("1.Manager")
#     print("2.Developer")
#     print("3.Intern")
#     print("4.employee")
#     print("5.exit")
#     choice=int(input("Choose your role by choosing the number: "))
#     if choice==1:
#         team=int(input("Enter the team size : "))
#         emp=manager(m1,m2,team)
#         emp.show()
#         emp.show_manager()

#     elif choice==2:
#         lang = input("Enter your programming language : " )
#         emp = developer(m1,m2,lang)
#         emp.show()
#         emp.show_devop()

#     elif choice==3:
#         duration = int(input("Enter the number of months completed : "))
#         emp = intern(m1,m2,duration)
#         emp.show()
#         emp.show_intern()
#     elif choice==4:
#         emp.show()
#     elif choice==5:
#         break
#     else :
#         print("error")
   



# #RunTime Polymorphism - method overriding - Parent and child class have same function, child overrides parent’s version
# class Animal:
#     def sound(self):
#         print("Animal makes a sound")
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# class Cat(Animal):
#     def sound(self):
#         print("Cat meows")

# #Objects
# a= Animal()
# d=Dog()
# c= Cat()
# #Method Calls
# a.sound()
# d.sound()
# c.sound()



# # Compile time Polymorphism - Method overloading - Two functions with same name but different parameters
#                           # python doesnt follow compile time polymorphism ,because in Python, the latest defined function overwrites the previous one with the same name,so it gives error
#                            #But we can mimic compile-time polymorphism by using: Default parameters, or *args (variable-length arguments)
        
# class Calculator:          
#     def add(self ,a,b):    
#         return a+b
#     def add(self,a,b,c):
#         return a+b+c
    
# calc= Calculator()
# print(calc.add(5))
# print(calc.add(5,10))
# print(calc.add(5,10,15))


# class Calculator:       
#     def add(self ,*args):  # *args parameter lets the function accept any number of arguments.
#         return sum(args)
    
# calc= Calculator()
# print(calc.add(5))
# print(calc.add(5,10))
# print(calc.add(5,10,15))


# class Calculator:
#     def add(self,*args):
#         if len(args) == 2:
#             print("Adding 2 numbers")
#             return args[0] +args[1]
#         elif len(args)==3:
#             print("Adding 3 numbers")
#             return args[0] +args[1]+args[2]
#         else:
#             print("Unsupported number of arguments")
#             return None
        
# calc= Calculator()
# print(calc.add(5,10))
# print(calc.add(5,10,15))
# print(calc.add(5,10,15,20))


# isinstance() method - for type checking
# class Calculator:
#     def add(self,a,b):
#         if isinstance(a,int) and isinstance(b,int):
#             return a+b
#         elif isinstance(a,str) and isinstance(b,str):
#             return a+ " " + b
#         else:
#             return "Invalid Type"
# calc = Calculator()
# print(calc.add(5,10))
# print(calc.add("Hello","World"))


# # Accessibility modifier:-
# # Public → name (no underscores) : Accessible everywhere
# # Protected → _name(single underscore) : Accessible within class & subclass
# # Private → __name (double underscore) : Accessible only inside class(not even in subclass/child class)

# #Encapsulation Public member
# class Car:
#     def __init__(self,brand,price):
#         self.brand= brand#public
#         self.price= price#public
# car1 = Car("BMW",5500000)
# print(car1.brand)
# print(car1.price)

# # New class to check access
# class Garage:
#     def show_car_info(self, car_obj):
#         print("Brand:", car_obj.brand)   #  Accessible
#         print("Price:", car_obj.price)   #  Accessible
# g = Garage()
# g.show_car_info(car1)


# #Encapsulation Protected member
# class Car:
#     def __init__(self):
#         self._speed = 120
# class SportsCar(Car): #protected member is accessible in sub class(child class)
#     def show_speed(self):
#         print("Speed:",self._speed)
# car= SportsCar()
# car.show_speed()
# print(car._speed)

# #Encapsulation Private member
# class Bank:
#     def __init__(self,balance):
#         self.__balance= balance
# b1=Bank(5000)
# print(b1.__balance)#error: we cant access outside the class

# #GetterSetter method is used to access private members outside the class
# #Getter method to access (returns something to us)
# class Bank:
#     def __init__(self,balance):
#         self.__balance = balance

#     def get_balance(self):
#         return self.__balance
# b= Bank(5000)
# print(b.get_balance())

# #Setter method to access (we can change something with its help)
# class Bank:
#     def __init__(self,balance):
#         self.__balance = balance
#     def get_balance(self):
#         return self.__balance
#     def set_balance(self,amount):
#         if amount>0:
#             self.__balance= amount
#         else:
#             print("Invalid Amount")
# b=Bank(5000)
# b.set_balance(9000)
# print(b.get_balance())


# class BankAccount:
#     def __init__(self,acc_holder,acc__number,balance):
#         self.acc_holder = acc_holder
#         self.acc_number = acc__number

#         self.__balance = balance
#     def get_balance(self):
#         return self.__balance
#     def deposit(self,amount):
#         if amount>0:
#             self.__balance+=amount
#             print(f"rupees{amount}deposited successfully!") 
#         else:
#             print("Invalid deposit amount!")
#     def withdraw(self,amount):
#         if amount <=0:
#             print("Invalid withdrawal amount")
#         elif amount > self.__balance:
#             print("Insufficient balance")
#         else:
#             self.__balance -= amount
#             print(f"Rupees{amount} withdrawn successfully")
#         def show_account(self):
#             print("\n--- Bank Account Details---")
#             print("Account Holder:", self.acc_holder)
#             print("Account Number:", self.acc_number)
#             print("Current Balance:Rupees", self.__balance) 

# name=input("Enter Account Holder name:")
# acc_no = input("Enter account number:")
# balance = float(input("Enter opening balance:"))

# acc= BnakAccount(name, acc_no, balance)
# acc.show_account()

# while True:
#     print("\n---MENU---")
#     print("1.Deposit Money")
#     print("1.Withdraw Money")
#     print("3. Check Balance")
#     print("4. Exit ")

#     choice=int(input("Enter your choice:"))
#     if choice == 1:
#         amt = float(input("Enter amount to deposit:"))
#         acc.deposit(amt)
#     elif choice == 2:
#         amt = float(input("Enter amount to withdraw:"))
#         acc.withdraw(amt)
#     elif choice == 3:
#         print("Available Balance: Rupees", acc.get_balance())
#     elif choice == 4:
#         print("Thank you for using our bank!")
#         break
#     else:
#         print("Invalid option! Try again.")


#NumPy - 'pip3 numpy' to install numpy
import numpy
arr= numpy.array([1,2,3,4,5])
print(arr)
print(type(arr)) #ndarray 

import numpy as np
arr= np.array([1,2,3,4,5,6])
print(arr)
print(arr[0])
print(arr[1:5])
print(arr.dtype) #data type for array element
arr1 = np.array(['apple','banana'])
print(arr1.dtype)# U6 - U:unicode, 6: maximum length of string available(here banana)

import numpy as np
arr= np.array([1,2,3,4], dtype= 'i4') #
print(arr)
print(arr.dtype)#int64 on 64-bit machines(mac), int32 on 32-bit ones(window)

import numpy as np
arr= np.array([1,2,3,4,5], dtype='a')
print(arr)
print(arr.dtype)

import numpy as np
arr = np.array([1,2,3,4,5])
newarr = arr.astype('i')
print(newarr.dtype)
print(arr.dtype)

arr1 = np.array([1.1,0,3.1])
newarr1= arr1.astype(bool)
print(newarr1)
print(newarr1.dtype)

import numpy as np
arr = np.array([1,2,3,4,5])
x= arr.copy() #if we change something in arr , x wont change
y=arr.view() #if we change something in arr , y will change
arr[0]=42
print(arr)
print(x)
print(y)

# import numpy as np
# arr = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# newarr= arr.reshape(6,2) 
# print(newarr)

# arr1= ([arr1[1,2],[3,4]])
# newarr.shape(arr)

def f(x,y=5,*args):
    return x+y+sum(args)
print(f(2,3,4,5))