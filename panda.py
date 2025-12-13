import pandas as pd
data = {'Name':['A','B','C'],'Age':[20,25,30]}
df = pd.DataFrame(data)
print(df)

import pandas as pd
s = pd.Series([10,20,30,40])
print(s)
print(s[2])

import pandas as pd
data = {'Name':['Tom','Jerry','Spike'],'Marks':[85,75,90]}
df = pd.DataFrame(data)
print(df['Marks'])

import pandas as pd
df = pd.DataFrame({'A':[1,2,3],'B':[4,5,6],'C':[7,8,9]})
#select column 
print(df['A'])
#select rows by index label
print(df.loc[1])
#select rows by integer position
print(df.iloc[0:2]) #first 2 rows
#conditional selection
print(df[df['B']>4])
 
import pandas as pd
df = pd.DataFrame({'A':[1,2,3],'B':[4,5,6],'C':[7,8,9]})
df['D'] = df['A'] + df['B'] #creating new column
df['E'] = df['A'] + df['B'] + df['C']
df.loc[1,'A'] = 100 #update a value
# df = df.drop('C', axis=1) 
df = df.drop(['C', 'D','E'], axis=1)#to delete a column, axis=0(rows),axis=1(column)
df = df.drop(2, axis=0) #to delete a row 
df = df.rename(columns={'A':'Alpha'})
print(df)

import pandas as pd
df = pd.DataFrame({'Name':['A','B','C','D'],'Age':[25,30,35,40]})
# print(df[df['Age']>30])
# print(df[(df['Age'] > 25) & (df['Age'] < 40)])
print(df.sort_values('Age',ascending=False))
print(df.sort_values('Name'))

import pandas as pd
df = pd.DataFrame({'Team':['A','B','C','D'],'Score':[10,20,30,40]})
print(df.groupby('Team').sum())

import pandas as pd
df1 = pd.DataFrame({'A':[1,2,3]}, index=['x','y','z'])
df2 = pd.DataFrame({'B':[4,5,6]}, index=['x','y','z'])
print(df1.join(df2))

import pandas as pd

df1 = pd.DataFrame({'A': [1, 2, 3]})
df2 = pd.DataFrame({'A': [4, 5, 6]})

print(pd.concat([df1, df2]))

print(pd.concat([df1, df2], axis=1))

import pandas as pd
df = pd.DataFrame({'Date':['2025-01-01','2025-02-10','2025-03-15']})

df['Date'] = pd.to_datetime(df['Date']) #converts string date to actual date foramt

print(df['Date'].dt.month) #to access the months
print(df['Date'].dt.day)  # to access the days
print(df[df['Date']>'2025-02-01']) #for days greater than given


import pandas as pd

df = pd.DataFrame({
    'Name': ['Hazel', 'Aayush', 'Riya'],
    'Age': [20, 21, 19],
    'City': ['Mumbai', 'Delhi', 'Bangalore']
})

# Save as JSON
df.to_json('my_data.json', orient='records', indent=4) 
# for orient Each row becomes a JSON object (best format).
#Pretty formatting with 4 spaces per level.



import pandas as pd

df = pd.DataFrame({
    'Name': ['Hazel', 'Aayush', 'Riya'],
    'Age': [20, 21, 19],
    'City': ['Mumbai', 'Delhi', 'Bangalore']
})

# Save as CSV
df.to_csv('my_data.csv', index=False)


import pandas as pd
df = pd.read_csv('my_data.csv')
print(df)
df.to_csv('output.csv',index = False)
df3 = pd.read_json('my_data.json')
print(df3)

# Notes/examples (kept as comments so the file stays valid Python):
# To read a CSV file into a DataFrame:
# df = pd.read_csv('file.csv')
# print(df)
# To write a DataFrame to CSV:
# df.to_csv('newfile.csv')
# To write without the index column:
# df.to_csv('newfile.csv', index=False)  # saves without index to keep the file clean

import numpy as np
arr = np.array([10,20,30,40,50])
print('Mean', np.mean(arr))
print('Median',np.median(arr))
print('standard deviation',np.std(arr))
print('Variance', np.var(arr))
print('sum',np.sum(arr))
print('min',np.min(arr))
print('max',np.max(arr))

import numpy as np

A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

# matrix addition
print('add:\n', A + B)

import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D'],
    'Age': [25, np.nan, 30, np.nan]
})

print(df.isnull())
print(df.dropna())
print(df.fillna(0))