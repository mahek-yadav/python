# NumPy - 'pip3 install numpy' to install numpy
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

import numpy as np
arr = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
newarr= arr.reshape(6,2) 
print(newarr)

arr1= ([arr1[1,2],[3,4]])
newarr.shape(arr)

def f(x,y=5,*args):
    return x+y+sum(args)
print(f(2,3,4,5))
