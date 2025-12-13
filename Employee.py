class Student:
    name=""    # Attributes are variables that belong to a class
    rollno=0
    def display(self):# self is used to access the current instance of the class
        print("Name:",self.name)
        print("Roll No:",self.rollno)
s1=Student()
s1.display()
s1.name="Mahek"
s1.rollno=101
s1.display()

class Employee:
    name=""
    salary=0
    department=""
    def display(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Department:",self.department)
e1=Employee()
e1.name="Mahek"
e1.salary=100000
e1.department="HR"
e1.display()

class Employee:
    name=input("Enter name:")
    salary=int(input("Enter salary:"))
    department=input("Enter department:")
    def display(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Department:",self.department)
e1=Employee()
e1.display()

class Student:
    def __init__(self,name,rollno): #__init__ is a constructor that initializes the attributes of the class
        self.name=name
        self.rollno=rollno
    def display(self):
        print("Name:",self.name)
        print("Roll No:",self.rollno)
s1=Student("Mahek",101)
s1.display()
s2=Student("Hazel",102)
s2.display()

class Student:
    college="ABC College" #class variable shared by all instances
    def __init__(self,name):
        self.name = name  #instance variable unique to each instance
s1=Student("Mahek")
s2=Student("Hazel")
print(s1.college)
print(s2.college)
Student.college="XYZ College" #modifying class variable
print(s1.college)
print(s2.college)

#Custom exceptions
class InsufficientBalanceError(Exception):
    def __init__(self):
        super().__init__(
            f"Insufficient Funds!!!"
        )

#ATM Account class
class ATMAccount:
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError()
        self.balance -= amount
        print(f"Rupees {amount} withdrawn successfully ")
        print(f"Remaining balance: Rupees {self.balance}")

#---------Usage---------  
try:
    account = ATMAccount(1000)  # Initial balance of 1000
    account.withdraw(1500)      # Attempt to withdraw 1500
except Exception as e:
    print(e)
    
class Student:
    def __init__(self, name, age):   #when object is created init method (constructor) is called automatically
        self.name = name
        self.age = age

s1 = Student("Mahek", 19)  #creating object s1 of class Student
s2 = Student("Trisha", 20) #creating object s2 of class Student   
print(s1.name, s1.age)  #accessing attributes of object s1
print(s2.name, s2.age)  #accessing attributes of object s2
print(s1)  #prints memory address of object s1 
s1=Student("Mahek Yadav",19) #s1 now points to new object    

class Student:
    def __init__(self, name, roll,m1,m2,m3):
        self.name = name
        self.roll = roll
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
        self.total=m1+m2+m3
        self.average=self.total/3
        self.show_report()

#Display report card
    def show_report(self):
        print("\n----- Student Report Card -----")
        print("Name : ", self.name)
        print("Roll No : ", self.roll)
        print("Marks : ", self.m1, self.m2, self.m3)
        print("Total : ", self.total)
        print("Average : ", round(self.average, 2)) # rounding to 2 decimal places

#Taking input from user
name=input("Enter student name: ")
roll=int(input("Enter roll number: "))
m1=int(input("Enter marks for subject 1: "))
m2=int(input("Enter marks for subject 2: "))
m3=int(input("Enter marks for subject 3: "))

        
class Employee:
    #Constructor
    def __init__(self, emp_id,name):
        self.emp_id = emp_id
        self.name = name
        self.attendance = 0.  #starts from 0 for each employee
        self.mark_present()
        self.show_details()
        print("\n")

    #Mark attendance
    def mark_present(self):
        self.attendance += 1
        print(f"{self.name} marked present. Total : {self.attendance}")

    #Display employee details
    def show_details(self):
        print("----- Employee Details -----")
        print("Employee ID : ", self.emp_id)
        print("Name : ", self.name)
        print("Attendance : ", self.attendance)

#Creating object of Employee class
e1=Employee(101,"Mahek")
e2=Employee(102,"Trisha")

#Mark present
e1.mark_present()
e2.mark_present()

#Taking input from user
emp_id=int(input("Enter employee ID: "))
name=input("Enter employee name: ")
e1=Employee(emp_id,name)

Inheritance
class Person:
    def __init__(self,name):
        self.name=name

    def show(self):
        print("Name:", self.name)

class Student(Person): #Student inherits from Person
    def __init__(self,name,roll):
        super().__init__(name)  # calling parent constructor
        self.roll=roll
    
    def display(self):
        print("Roll no:",self.roll)

s1=Student("Mahek",101)
s1.show()
s1.display()
print("\n")
p1=Person("Trisha")
p1.show()
# p1.display() ##Attribute error:'Person' object has no attribute 'display', display is defined in student class and not in parent class, parent class cant inherit from student class
    

class Employee:
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id = emp_id

    def show_details(self):
        print("Name:",self.name)
        print("Employee ID:",self.emp_id)

#Child class 1 - Manager
class Manager(Employee):
    def __init__(self,name,emp_id,team_size):
        super().__init__(name,emp_id)
        self.team_size= team_size

    def show_manager_info(self):
        print("Role:Manager")
        print("Team size:",self.team_size)

#Child class 2 - Developer
class Developer(Employee):
    def __init__(self,name,emp_id,programming_lang):
        super().__init__(name,emp_id)
        self.programming_lang=programming_lang

    def show_developer_info(self):
        print("Role:Developer")
        print("Programming language", self.programming_lang)

#Child class 3 -Intern
class Intern(Employee):
    def __init__(self,name,emp_id,duration_months):
        super().__init__(name,emp_id)
        self.duration = duration_months

    def show_intern_info(self):
        print("Role:Intern")
        print("Internship duration",self.duration,"months")

#DEMO: Creating objects of each class
m1= Manager("Mahek",101,8)
d1= Developer("Trisha",102,"Python")
i1= Intern("Siya",103,6)

#Displaying Information
print("=== Manager details===")
m1.show_details()
m1.show_manager_info()

print("=== Developer details===")
d1.show_details()
d1.show_developer_info()

print("=== Intern details===")
i1.show_details()
i1.show_intern_info()
    


class Employee:
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id = emp_id

    def show_details(self):
        print("Name:",self.name)
        print("Employee ID:",self.emp_id)

#Child class 1 - Manager
class Manager(Employee):
    def __init__(self,name,emp_id,team_size):
        super().__init__(name,emp_id)
        self.team_size= team_size

    def show_manager_info(self):
        print("Role:Manager")
        print("Team size:",self.team_size)

#Child class 2 - Developer
class Developer(Employee):
    def __init__(self,name,emp_id,programming_lang):
        super().__init__(name,emp_id)
        self.programming_lang=programming_lang

    def show_developer_info(self):
        print("Role:Developer")
        print("Programming language", self.programming_lang)

#Child class 3 -Intern
class Intern(Employee):
    def __init__(self,name,emp_id,duration_months):
        super().__init__(name,emp_id)
        self.duration = duration_months

    def show_intern_info(self):
        print("Role:Intern")
        print("Internship duration",self.duration,"months")
   
print("Choose Employee Type:")  
print("1.Manager")
print("2.Developer")
print("3.Intern")
choice = int(input("Enter your choice(1-3):"))
name= input("Enter employee name:")
emp_id = input("Enter employee ID")
if choice == 1:
    team_size = int(input("Enter team size:"))
    emp= Manager(name, emp_id, team_size)
elif choice == 2:
    lang = input("Enter programming language:")
    emp= Developer(name, emp_id, lang)
elif choice == 3:
    duration = int(input("Enter internship duration (months):"))
    emp= Intern(name, emp_id, duration)
else:
    print("Invalid choice")
    exit()

print("\n=== EMPLOYEE DETAILS===")
emp.show_details()
if choice == 1:
    emp.show_manager_info()
elif choice == 2:
    emp.show_developer_info()
elif choice == 3:
    emp.show_intern_info()


class Employee:
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id = emp_id

    def show_details(self):
        print("Name:",self.name)
        print("Employee ID:",self.emp_id)

#Child class 1 - Manager
class Manager(Employee):
    def __init__(self,name,emp_id,team_size):
        super().__init__(name,emp_id)
        self.team_size= team_size

    def show_manager_info(self):
        print("Role:Manager")
        print("Team size:",self.team_size)

#Child class 2 - Developer
class Developer(Employee):
    def __init__(self,name,emp_id,programming_lang):
        super().__init__(name,emp_id)
        self.programming_lang=programming_lang

    def show_developer_info(self):
        print("Role:Developer")
        print("Programming language", self.programming_lang)

#Child class 3 -Intern
class Intern(Employee):
    def __init__(self,name,emp_id,duration_months):
        super().__init__(name,emp_id)
        self.duration = duration_months

    def show_intern_info(self):
        print("Role:Intern")
        print("Internship duration",self.duration,"months")
while True:
    m1=input("Enter you name : ")
    m2=int(input("Enter your employee code : "))
    print("1.Manager")
    print("2.Developer")
    print("3.Intern")
    print("4.employee")
    print("5.exit")
    choice=int(input("Choose your role by choosing the number: "))
    if choice==1:
        team=int(input("Enter the team size : "))
        emp=manager(m1,m2,team)
        emp.show()
        emp.show_manager()

    elif choice==2:
        lang = input("Enter your programming language : " )
        emp = developer(m1,m2,lang)
        emp.show()
        emp.show_devop()

    elif choice==3:
        duration = int(input("Enter the number of months completed : "))
        emp = intern(m1,m2,duration)
        emp.show()
        emp.show_intern()
    elif choice==4:
        emp.show()
    elif choice==5:
        break
    else :
        print("error")
   


