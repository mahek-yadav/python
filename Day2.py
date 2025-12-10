import random
def get_numbers():
	return random.randint(1,20), random.randint(1,20)
a,b=get_numbers()
print("Sum:", a+b)
a,b=get_numbers()
print("Difference:", a-b)
a,b=get_numbers()
print("Product:", a*b)
a,b=get_numbers()
print("Division:", a/b)
a,b=get_numbers()
print("Floor Division:", a//b)
a,b=get_numbers()
print("Remainder:", a%b)
a,b=get_numbers()
print("Exponentiation:", a**b)

a=int(input("Enter a number: "))
a+=5
print("sum:",a) #assignment operators cant be used inside print
a-=3
print("difference:",a)
a*=2
print("product:",a)
a/=4
print("division:",a)


a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

#Logical operators
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
a=bool(a) # any number other than zero is True and zero is false
b=bool(b)
print(a and b)
print(a or b)
print(not a)
print(not b)
print(not (a and b))
print(not (a or b))

a=[1,2,3]
b=a
c=[1,2,3]
print(id(a)) #prints memory address of a
print(id(b)) #prints memory address of b
print(id(c)) #prints memory address of c
print(a is b) #True because both a and b point to same object
print(a is c) #False because a and c point to different objects even though they have same values
print(a is not b) #False because a and b point to same object
print(a is not c) #True because a and c point to different objects

a="mahek"
b="mahek"
print(id(a))
print(id(b))
print(a is b) #True because of string interning both a and b point to same object
print(a is not b) #False because both a and b point to same object

a=[1,2,3]
b=[1,2,3]
print(a==b) #True because both have same values
print(a is b) #False because they point to different objects