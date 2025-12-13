# Accessibility modifier:-
# Public → name (no underscores) : Accessible everywhere
# Protected → _name(single underscore) : Accessible within class & subclass
# Private → __name (double underscore) : Accessible only inside class(not even in subclass/child class)

#Encapsulation Public member
class Car:
    def __init__(self,brand,price):
        self.brand= brand#public
        self.price= price#public
car1 = Car("BMW",5500000)
print(car1.brand)
print(car1.price)

# New class to check access
class Garage:
    def show_car_info(self, car_obj):
        print("Brand:", car_obj.brand)   #  Accessible
        print("Price:", car_obj.price)   #  Accessible
g = Garage()
g.show_car_info(car1)


#Encapsulation Protected member
class Car:
    def __init__(self):
        self._speed = 120
class SportsCar(Car): #protected member is accessible in sub class(child class)
    def show_speed(self):
        print("Speed:",self._speed)
car= SportsCar()
car.show_speed()
print(car._speed)

#Encapsulation Private member
class Bank:
    def __init__(self,balance):
        self.__balance= balance
b1=Bank(5000)
print(b1.__balance)#error: we cant access outside the class

#GetterSetter method is used to access private members outside the class
#Getter method to access (returns something to us)
class Bank:
    def __init__(self,balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance
b= Bank(5000)
print(b.get_balance())

#Setter method to access (we can change something with its help)
class Bank:
    def __init__(self,balance):
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def set_balance(self,amount):
        if amount>0:
            self.__balance= amount
        else:
            print("Invalid Amount")
b=Bank(5000)
b.set_balance(9000)
print(b.get_balance())


class BankAccount:
    def __init__(self,acc_holder,acc__number,balance):
        self.acc_holder = acc_holder
        self.acc_number = acc__number

        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"rupees{amount}deposited successfully!") 
        else:
            print("Invalid deposit amount!")
    def withdraw(self,amount):
        if amount <=0:
            print("Invalid withdrawal amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print(f"Rupees{amount} withdrawn successfully")
        def show_account(self):
            print("\n--- Bank Account Details---")
            print("Account Holder:", self.acc_holder)
            print("Account Number:", self.acc_number)
            print("Current Balance:Rupees", self.__balance) 

name=input("Enter Account Holder name:")
acc_no = input("Enter account number:")
balance = float(input("Enter opening balance:"))

acc= BnakAccount(name, acc_no, balance)
acc.show_account()

while True:
    print("\n---MENU---")
    print("1.Deposit Money")
    print("1.Withdraw Money")
    print("3. Check Balance")
    print("4. Exit ")

    choice=int(input("Enter your choice:"))
    if choice == 1:
        amt = float(input("Enter amount to deposit:"))
        acc.deposit(amt)
    elif choice == 2:
        amt = float(input("Enter amount to withdraw:"))
        acc.withdraw(amt)
    elif choice == 3:
        print("Available Balance: Rupees", acc.get_balance())
    elif choice == 4:
        print("Thank you for using our bank!")
        break
    else:
        print("Invalid option! Try again.")

