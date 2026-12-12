import numpy as np
#importing pandas to with alisa name as pd
import pandas as pd

labels=['a','b','c']
#used for custom label

my_list=[10,20,30]
array=np.array([10,20,30])
#creating a simple numpy array 


d={1:10,2:20,3:30}

#converting list to pandas series
pd.Series(my_list)
#the series created
# 0---->10
# 1---->20
# 2---->30
#pandas series are vertical and are one above another

#to set our custom labels we use it as:
pd.Series(my_list,index=labels)
# 'a'---->10
# 'b'---->20
# 'c'---->30

#series using arrays(only 1d because, series itself is 1d)
pd.series(array)
#using 2d arrays---->error

#creating using dictionaries
pd.Series(d)
#it already comes with the key-value pair in Series
