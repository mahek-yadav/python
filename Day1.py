# a=10
# print(type(a))
a=10
print(type(a))
b=5.5
print(type(b))

a=None
print(type(a))

firstname="Mahek"
lastname="Yadav"
print(f"my name is {firstname} {lastname}")

d='c'
print(type(d))
e="c"
print(type(e))

f='String'
print(type(f))
g="String"
print(type(g))

z=3+5j
print(type(z))

a=5
b=3.5
c='hey'
e=True
l =[1,2,3]
t=(1,2,3)
d={'name':'mahek','age':19}
print(type(a),type(b),type(c),type(e),type(l),type(t),type(d))




a=eval(input("Enter anything"))
print('type of anything is',type(a))

a=2
b='hey'
if type(a)==type(b):
	print("same type")
else:
	print("different type")

  
a = "10"
print("Original value:", a)
print("Type:", type(a))
print()

b = int(a)
print("After converting to int:", b)
print("Type:", type(b))
print()

c = float(b)
print("After converting to float:", c)
print("Type:", type(c))
print()
    
h = bool(0)
print("Converting 0 to bool:", h)
print("Type:", type(h))

a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
print("Sum:", a+b)
print("Difference:", a-b)
print("Product:", a*b)
print("Division:", a/b)
print("Floor Division:", a//b)
print("Remainder:", a%b)
print("Exponentiation:", a**b)