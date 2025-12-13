#RunTime Polymorphism - method overriding - Parent and child class have same function, child overrides parent’s version
class Animal:
    def sound(self):
        print("Animal makes a sound")
class Dog(Animal):
    def sound(self):
        print("Dog barks")
class Cat(Animal):
    def sound(self):
        print("Cat meows")

#Objects
a= Animal()
d=Dog()
c= Cat()
#Method Calls
a.sound()
d.sound()
c.sound()



# Compile time Polymorphism - Method overloading - Two functions with same name but different parameters
#                            python doesnt follow compile time polymorphism ,because in Python, the latest defined function overwrites the previous one with the same name,so it gives error
#                            But we can mimic compile-time polymorphism by using: Default parameters, or *args (variable-length arguments)
        
class Calculator:          
    def add(self ,a,b):    
        return a+b
    def add(self,a,b,c):
        return a+b+c
    
calc= Calculator()
print(calc.add(5))
print(calc.add(5,10))
print(calc.add(5,10,15))


class Calculator:       
    def add(self ,*args):  # *args parameter lets the function accept any number of arguments.
        return sum(args)
    
calc= Calculator()
print(calc.add(5))
print(calc.add(5,10))
print(calc.add(5,10,15))


class Calculator:
    def add(self,*args):
        if len(args) == 2:
            print("Adding 2 numbers")
            return args[0] +args[1]
        elif len(args)==3:
            print("Adding 3 numbers")
            return args[0] +args[1]+args[2]
        else:
            print("Unsupported number of arguments")
            return None
        
calc= Calculator()
print(calc.add(5,10))
print(calc.add(5,10,15))
print(calc.add(5,10,15,20))


isinstance() method - for type checking
class Calculator:
    def add(self,a,b):
        if isinstance(a,int) and isinstance(b,int):
            return a+b
        elif isinstance(a,str) and isinstance(b,str):
            return a+ " " + b
        else:
            return "Invalid Type"
calc = Calculator()
print(calc.add(5,10))
print(calc.add("Hello","World"))


