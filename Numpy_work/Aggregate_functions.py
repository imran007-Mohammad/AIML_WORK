import numpy as np

array=np.array([[1,2,3,4,5],
                [6,7,8,9,10]])

#SUM AGGREGATE FUNCTION
print(np.sum(array))

#MEAN AGGREGATE FUNCTION
print(np.mean(array))

#STANDARD DEVIATION AGGREGATE FUNCTION
print(np.std(array))

#VARIANCE AGGREGATE FUNCTION
print(np.var(array))

#MINIMUM VALUE AGGREGATE FUNCTION
print(np.min(array))

#MAXIMUM VALUE AGGREGATE FUNCTION
print(np.max(array))

#POSITION OF MIN VALUE AGGREGATE FUNCTION
print(np.argmin(array))

#POSITION OF MAX VALUE AGGREGATE FUNCTION
print(np.argmax(array))

#SUM ALL COLUMNS
print(np.sum(array, axis=0))

#SUM OF ALL ROWS
print(np.sum(array,axis=1))