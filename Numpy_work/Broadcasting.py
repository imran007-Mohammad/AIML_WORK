import numpy as np

#Broadcasting allows numpy to perform operations on array
#with diffrent shapes by virtually expanding dimensions
#so they can match the larger array's shape

#-----RULES TO BRODCAST-----
#Read shape from right to left
#The dimension have the same size
#OR
#one of the dimension has a size of 1

#a(4x3)*b(1x3)----->result(4x3)

#EXAMPLE
array1=np.array([[1,2,3,4]])
array2=np.array([[1],[2],[3],[4]])

print(array1.shape) #(1,4)
print(array2.shape) #(4,1)

print(array1*array2)
#output:
# [[1,2,3,4]
#  [2,4,6,8]
#  [3,6,9,12]
#  [4,8,12,16]]

#Incase of mismatch of shape apart form rules
#WE get an error as:
#ValueError: operands could not be bradcasted together with shapes (n1,m1) (n2,m2)

array1=np.array([[1,2,3,4,5,6,7,8,9,10]])
array2=np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])

print(array1.shape) #(1,10)
print(array2.shape) #(10,1)

print(array1*array2) #A 10x10 matrix