import numpy as np
import pandas as pd

data={
    'A':[1,2,np.nan,4,5],
    'B':[np.nan,2,3,4,5],
    'C':[1,2,3,np.nan,np.nan],
    'D':[1,np.nan,np.nan,np.nan,5]
}
#np.nan--->Null value
df=pd.DataFrame(data)
print(df)
# OUTPUT
#      A    B    C    D
# 0  1.0  NaN  1.0  1.0
# 1  2.0  2.0  2.0  NaN
# 2  NaN  3.0  3.0  NaN
# 3  4.0  4.0  NaN  NaN
# 4  5.0  5.0  NaN  5.0


#2.Checking values are null values or not:
print(df.isna())
# OUTPUT
#        A      B      C      D
# 0  False   True  False  False
# 1  False  False  False   True
# 2   True  False  False   True
# 3  False  False   True   True
# 4  False  False   True  False


#3. COUNTING NULL VALUES IN EACH COLUMN
print(df.isna().sum())
# OUTPUT
# A    1
# B    1
# C    2
# D    3
# dtype: int64


#4. CHECKING MISSING VALUES IN EACH COLUMN
print(df.isna().any())
#True-----> empty values available
#False---> empty values not avialable
# OUTPUT
# A    True
# B    True
# C    True
# D    True
# dtype: bool

#5. REMOVING MISSING VALUES 
print(df.dropna())#Deletes All rows with atleast one null value
# OUTPUT
# Empty DataFrame
# Columns: [A, B, C, D]
# Index: []
#if we are having atleast one row with no null values then
#it will be left out and others are deleted 


#6.USING THRESH TO REMOVE MISSING VALUE WITH CONSTRAINT
data2={
    'A':[1,2,3,4,5],
    'B':[np.nan,2,3,4,5],
    'C':[1,2,3,np.nan,np.nan],
    'D':[1,np.nan,np.nan,np.nan,5]
}
df2=pd.DataFrame(data2)
print(df2.dropna(thresh=3))#The rows with no of non null values equal or greater to thresh are 
#left anf remaing are deleted
# OUTPUT
#    A    B    C    D
# 0  1  NaN  1.0  1.0
# 1  2  2.0  2.0  NaN
# 2  3  3.0  3.0  NaN
# 4  5  5.0  NaN  5.0

#7. TO FILL THE NULL VALUES:
#Filling is done column wise
print(df2.fillna(0))
# OUTPUT
#    A    B    C    D
# 0  1  0.0  1.0  1.0
# 1  2  2.0  2.0  0.0
# 2  3  3.0  3.0  0.0
# 3  4  4.0  0.0  0.0
# 4  5  5.0  0.0  5.0


#8. TO FILL DIFFRENT VALUES IN DIFFRENT COLUMNS
#Filling is always done column wise
values={'A':0,'B':100,'C':300,'D':24}
print(df2.fillna(value=values))
# OUTPUT
#    A      B      C     D
# 0  1  100.0    1.0   1.0
# 1  2    2.0    2.0  24.0
# 2  3    3.0    3.0  24.0
# 3  4    4.0  300.0  24.0
# 4  5    5.0  300.0   5.0

#IMP: to make changes permanent we need to add "implace=True"


#9. FILLING VALUES OF DATA USING "MEAN-VALUES"
print(df2.fillna(df2.mean()))
# OUTPUT
#    A    B    C    D
# 0  1  3.5  1.0  1.0
# 1  2  2.0  2.0  3.0
# 2  3  3.0  3.0  3.0
# 3  4  4.0  2.0  3.0
# 4  5  5.0  2.0  5.0

