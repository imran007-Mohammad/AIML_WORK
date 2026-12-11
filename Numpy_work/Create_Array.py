import numpy as np
#creating zero array:
#syntax np.zeros(shape,dtype=float)
#default type ---> float64 

arr=np.zeros(5)#[0. 0. 0. 0. 0.]
arr1=np.zeros((2,3)) #2 rows and 3 columns of 0

#similarly for 1's
#syntax: np.ones(shape,dtype=float)

arr2=np.ones((3,3)) #3x3 matrix of 1s

#similarly np.empty(shape) allocates the memory of that 
#shape but keeps it empty

array=np.empty((3,4)) #3x4 matrix of empty blocks

#we can also fill the array with some particular value
#synatx: np.full(shape,no to fill with,datatype)
array2=np.full((3,2),12,dtype=float)

#filling with constants
arr=np.full(5,np.nan)


#syntax: np.eye(N,M=none,K=none)
matrix=np.eye(3) #matrix with diagonal elements as 1 and 0's remaining
#if k>0 ---->shift up/right
# if k<0 ----> shift down/left

#similarly for random number identity matrix
np.identity(3)


#to build or extract diagonal matrix
np.diag([1, 2, 3])        # 1D input -> builds a 2D matrix with these on the diagonal
# [[1 0 0]
#  [0 2 0]
#  [0 0 3]]

m = np.array([[1,2,3],[4,5,6],[7,8,9]])
np.diag(m)                # 2D input -> extracts diagonal: [1 5 9]
np.diag(m, k=1)           # [2 6]

#np.arange(start, stop, step) is like Python's range, 
#but, it returns an array and allows float steps. stop is excluded.
np.arange(5)             # [0 1 2 3 4]
np.arange(2, 10, 2)      # [2 4 6 8]
np.arange(0, 1, 0.25)    # [0.   0.25 0.5  0.75]

#Warning: with float steps,
#rounding errors can change the number of elements. Prefer linspace for floats.

#np.linspace(start, stop, num=50, endpoint=True) gives a fixed number of points,
#evenly spaced. stop is included by default.


np.linspace(0, 1, 5)                  # [0.   0.25 0.5  0.75 1.  ]
np.linspace(0, 1, 5, endpoint=False)  # [0.  0.2 0.4 0.6 0.8]
np.linspace(0, 10, 5, retstep=True)   # also returns the step size

#np.logspace(start, stop, num=50, base=10.0) gives points evenly spaced on a log scale.
#The values are base**start to base**stop.
np.logspace(0, 3, 4)       # [   1.   10.  100. 1000.]
np.logspace(0, 3, 4, base=2)  # [1. 2. 4. 8.]  (2**0 ... 2**3)


#Usage of zero_like, one_like, full_like
a = np.array([[1, 2], [3, 4]])
np.zeros_like(a)        # [[0 0] [0 0]]
np.ones_like(a)         # [[1 1] [1 1]]
np.full_like(a, 9)      # [[9 9] [9 9]]
np.full_like(a, 9.5)    # careful: dtype stays int, so 9.5 becomes 9!
np.full_like(a, 9.5, dtype=float)   # fix: override dtype
np.empty_like(a)

#np.fromfunction(function, shape, dtype=float) 
#builds an array by calling a function on the index coordinates of every element.
np.fromfunction(lambda i, j: i + j, (3, 3), dtype=int)
# [[0 1 2]
#  [1 2 3]
#  [2 3 4]]
np.fromfunction(lambda i, j: i * j, (3, 4), dtype=int)   # multiplication table

#np.fromiter(iterable, dtype, count=-1)
#builds a 1D array from any iterable, such as a generator. You must give a dtype.
np.fromiter((x**2 for x in range(5)), dtype=int)   # [ 0  1  4  9 16]