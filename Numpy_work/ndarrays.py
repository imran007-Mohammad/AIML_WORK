#to use numpy we need to include numpy library with alias name as np
#using np simplifies 
import numpy as np

#to check current version of numpy
print(np.__version__)

#problems faced in lists
li=[1,2,3,3]
print(li)
li=li*2 #duplicates the elements
print(li)

#list of numbers in numpy 
array=np.array([1,2,3,4])
print(array)
print(type(array)) #numnpy.ndarray

#to multiply elements by 2
array=array*2
print(array)

#1.Multi-dimensional arrays
arr=np.array('A')
print(arr.ndim) #used to know dimension of array(1)

arr1=np.array([1,2,3,2]) #1-D array

arr2=np.array([[1,2,3],[4,5,6]]) #2D-array

#We can go furthur upto n dimensions
#use "array_name.ndim" to get dimension of array
#we need to set elements with sequence in dim>1 or we get "Value Error"

#to get shape of array we can use "array_name.shape"
#example
#it return answer as tuple with shape of array
print(arr2.shape) #(2,3)
#for 3d array--->(depth,length,no. of elements in each element)

#Indexing in Multi-dimensional Arrays:
array=np.array([['a','b','c'],['c','d','e'],['f','g','h']])
print(array[0][2])  #cchain indexing--->slow
print(array[0,2]) #multidimenstional indexing --->Faster
#We can also use negative indexing


#String Concatenation
array=np.array([['a','b','c'],['c','d','e'],['f','g','h']])
word=array[0,2]+array[0,1]+array[1,2] #cbe
print(word)

#Slicing arrays
array=np.array([[1,2,3,4],
                [5,6,7,8],
                [9,10,11,12],
                [13,14,15,16]])
#array[slice expression]-->array[start:end:step]
print(array[0:3:2])  #Row-Selection
#end index is ---->Excluded

#output:
# [[1,2,3,4],
#  [9,10,11,12]]


#Column selection-->Mix multdimensional indexing and slicing
print(array[:,1])#access all rows and colums 1 --->[1,5,9,13]
#Mixinf slicing and multidimensional indexing
print(array[:,0:3])
#from all rows select column one to three
#output:
# [[1,2,3],
#  [5,6,7],
#  [9,10,11],
#  [13,14,15]]

print(array[:,1::2])
#from all rows select colums staring with 1 and with step 2
#output:
# [[2,4],
#  [6,8],
#  [10,12],
#  [14,16]]

#Selecting Quadrants
print(array[2:,0:2]) #3rd Quadrant



