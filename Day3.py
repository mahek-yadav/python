#mutability and identity
a=[1,2]
b=a
b.append(3)
print(a) # [1,2,3] because lists are mutable and both a and b point to same object
print(a is b) #True because both point to same object
print(b) # [1,2,3] 

fruits=["apple","banana","cherry","mango"]
print(fruits[0])#apple
print(fruits[2])#cherry.            #postive indexing starts from 0  (0,1,2,3.....)
print(fruits[-1])#mango.           #negative indexing starts from -1 (...-4 ,-3,-2,-1)

print(fruits[1:3])#['banana','cherry'] slicing
print(fruits[:2])#['apple','banana']
print(fruits[2:])#['cherry','mango']

fruits=["apple","banana","cherry"]
fruits[1]="kiwi" #modifying
print(fruits)#['apple','kiwi','cherry']
fruits[2]="banana"
print(fruits)#['apple','kiwi','banana']

fruits.insert(1,"orange") #inserting
print(fruits)#['apple','orange','kiwi','banana']
fruits.insert(3,"grape")
print(fruits)#['apple','orange','kiwi','grape','banana']
fruits.insert(5,"mango") 
print(fruits)#['apple','orange','kiwi','grape','banana','mango']
fruits.append("pineapple") #appending
print(fruits)#['apple','orange','kiwi','grape','banana','mango','pineapple']

fruits.remove("kiwi") #removing
print(fruits)#['apple','orange','grape','banana','mango','pineapple']
fruits.extend(["kiwi","watermelon"]) #extending
print(fruits)

fruits=['apple,'banana','cherry','mango]
fruits.extend(['apple'])
print(fruits)
fruits.extend(['apple','banana'])
print(fruits)

# a=1
# b=1
# print(a is b)

# fruits= ["apple","banana"]
# new_fruits= fruits + ["cherry"]
# print(new_fruits)
# fruits += ["mango"]
# print(fruits)
# fruits.remove("banana")
# print(fruits)

# removed_fruits= fruits.pop(1)
# print(removed_fruits)
# print(fruits)

# tuple and strings are immutable
# list and dictionary(only values can be changed and not key) are mutable
# list cannot be used as key in dictionary but tuple can be used
# (1,) this is a tuple with one element
# (1) this is an integer

thistuple=("apple","banana","cherry")
print(len(thistuple))

a= ("apple","banana","cherry")
b=('a','b','c')
c= ('true','false')
print(a)
print(b)
print(c)
f=()
print(type(f))
g={}
print(type(g))
h={1,2,3}
print(type(h))

t=tuple([1,2,3]) # changing list to tuple
print(type (t))
t1= tuple(("abc"))
print(type(t1))
print(t1)
t2 = tuple(("abc",))# add comma to make it a tuple with one element
print(t2)

tuple1=("apple","banana","cherry","orange","kiwi","melon","mango")
print(tuple1[-4:-1])

x=("apple","banana","cherry")
y=list(x)
y[1]="kiwi"
x=tuple(y)
print(x)

x=("apple","banana","cherry")
y=list(x)
y.append("orange")
print(y)

t=("a","b","c") 
x=list(t)
x.extend(["d","e","g"])#if any operations happens with list list will update in its origional list  unlike string string makes a new updated string
print(x)

t=("a","b","c","d","e")
(*x,y,z)=t
print(*x)
print(x)

#frozen set is immutable
fs = frozenset([1,2,3,4])
cp= fs.copy()
print(cp)
print(fs)

fs1 = frozenset([2,3])
print(fs.difference(fs1))
print(fs.intersection(fs1))
print(fs.isdisjoint(fs1))
print(fs.issubset(fs1))
print(fs.issuperset(fs1))
print(fs.union(fs1))

thisdict={
    "brand":"ford",
    "model":"mustang",
    "year":1964,
    "year":2020
}
print(thisdict ["brand"])
print(thisdict )# same key "year" is repeated only last value will be considered
print(len(thisdict))

thisdict1 ={
    "brand":"ford",
    "model":"mustang",
    "year":1964,
    "colors": ["red","white","blue"]
}
print(len(thisdict1))
print(type(thisdict1))

thisdict1 =dict(
    brand="ford",
    model="mustang",
    year=1964,
    colors=["red","white","blue"]
)
print(type(thisdict1))
a=thisdict1["model"]
print(a)
x=thisdict1.get("model")
print(x)
y=thisdict1.keys()
print(y)
z=thisdict1.values()
print(z)
w=thisdict1.items()
print(w)
thisdict1["year"]=2020
print(thisdict1)
thisdict1["colour"]="black" #adding new key value pair
print(thisdict1)
