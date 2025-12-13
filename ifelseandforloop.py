age = 20
if age >= 18:
    print("You are an adult.")
elif age >= 13:
    print("You are a teenager.")
else:
    print("You are a child.")

age = 20
has_id = False
if age>=18:
    if has_id:
        print("You are allowed to enter.")
    else:
        print("You need to show your ID.")
else:
    print("You are not allowed to enter.")

age = 20
is_member = True
if age >= 18 and (is_member or age >= 21):
    print("You are allowed to enter.")
else:
    print('Access denied.')

for i in range(5):
    print(i)

count = 0
while count < 5:
    print(count)
    count += 1

for i in range (10):
    if i == 4:
        break
    print(i)

for num in range(2,10,3):
    print(num)

def greet(name):
    print("Hello,",name)

greet("Alice")

def add(a, b):
    return a + b

result = add(3, 4)
print("The sum is:", result)

y = 20
def show():
    y=10
    print(y)

show()
print(y)

scores = [85, 90, 78, 92, 88]
print(sorted(scores))

for i in range(2,10,2):
    if i==6:
        break
    print(i,end=" ")
