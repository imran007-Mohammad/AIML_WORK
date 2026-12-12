import pandas as pd
import numpy as np

#1. CREATING A DATAFRAME:
data={
    'Name':['Imran','Mohammad','Shaik'],
    'Age':[18,19,20],
    'City':['Nellore','Hyderabad','Bangalore']
}
print(pd.DataFrame(data))
#output:
#       Name  Age       City
# 0     Imran   18    Nellore
# 1  Mohammad   19  Hyderabad
# 2     Shaik   20  Bangalore


#2.CREATING DATA FRAME USING A LSIT OF LISTS
data2=[
    ['Imran','Mohammad','Shaik'],
    [18,19,20],
    ['Nellore','Hyderabad','Bangalore']
]
print(pd.DataFrame(data2))
# OUTPUT
#          0          1          2
# 0    Imran   Mohammad      Shaik
# 1       18         19         20
# 2  Nellore  Hyderabad  Bangalore


#3.SETTING A CUSTOM COLUMS NAMES:
column=['Name','Age','City']
print(pd.DataFrame(data2,columns=column))
# OUTPUT
#       Name        Age       City
# 0    Imran   Mohammad      Shaik
# 1       18         19         20
# 2  Nellore  Hyderabad  Bangalore


# 4. INDEX ACCESING OF DATAFRAMES
#Keys are used to access columns
df = pd.DataFrame(data2,columns=column)
#single column selection
print(df['Name'])
# OUTPUT
# 0      Imran
# 1         18
# 2    Nellore
# Name: Name, dtype: object

#Multiple column selection:
print(df[['Name','City']])
# OUTPUT
#       Name       City
# 0    Imran      Shaik
# 1       18         20
# 2  Nellore  Bangalore

#5. ADDING A COLUMN TO A DATAFRAME
df['Salary']=[10000,20000,30000]
print(df)#--->No of values inserting should be equal to no of rows
# OUTPUT
#       Name        Age       City  Salary------>AXIS=1(Checks Axis=1)
# 0    Imran   Mohammad      Shaik   10000
# 1       18         19         20   20000
# 2  Nellore  Hyderabad  Bangalore   30000
# |
# |
# v
# axis=0(Checks Here)


#6. DELETING A COLUMN
df.drop('Salary',axis=1)#craeting a copy by removing the column
#But it does not directly delete the column from database
#To delete permenantely from data base:
df.drop('Salary',axis=1,implace=True)#Permenantely deletes column from data

#7.DELETING THE ROW:
#Similarly:
print(df.drop(0,axis=0))#duplicate with no column
df.drop(0,axis=0,implace=True)#Deletes rows permenantely from data

#8. SELECTING ROWS FROM DATA
print(df.loc[0])
# OUTPUT
# Name         Imran
# Age       Mohammad
# City         Shaik
# Salary       10000
# Name: 0, dtype: object

#selcting multiple rows
print(df.loc[[0,1]])
# OUTPUT
#     Name       Age   City  Salary
# 0  Imran  Mohammad  Shaik   10000
# 1     18        19     20   20000

#9.SELECTING ROWS AND COLUMNS AT A TIME:
# df.loc[['For rows']]['For colums']
print(df.loc[[0,1]][['Name','Salary']])
# OUTPUT
#     Name  Salary
# 0  Imran   10000
# 1     18   20000


#10.CONDITIONAL SELECTION:
# selecting only with people age above or equal to 19
print(df[df['Age']>=19])
#Output:
#        Name  Age       City  Salary
# 1  Mohammad   19  Hyderabad   20000
# 2     Shaik   20  Bangalore   30000

#Selecting using multiple conditions
print(df[(df['Age']>=19) & (df['City']=='Hyderabad')])
#Output:
#        Name  Age       City  Salary
# 1  Mohammad   19  Hyderabad   20000