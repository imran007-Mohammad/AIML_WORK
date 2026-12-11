import numpy as np

a = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])
a[0, 1]      # 20  (row 0, col 1)
a[-1, -1]    # 90
a[1]         # [40 50 60]  whole row
a[:, 1]      # [20 50 80]  whole column
a[0:2, 1:]   # [[20 30] [50 60]]  slicing
#Syntax is a[row, col], not a[row][col] (that also works but is slower).

#Indexing with a list or array of indices(or a boolean mask)
#instead of a single number or slice.
a = np.array([10, 20, 30, 40, 50])
a[[0, 2, 4]]          # [10 30 50]
a[[4, 0, 0]]          # [50 10 10]   order and repeats are allowed
#On 2D arrays:
a[[0, 2]]             # rows 0 and 2
a[[0, 1, 2], [0, 1, 2]]   # pairs (0,0),(1,1),(2,2) -> [10 50 90]
a[np.ix_([0, 2], [0, 2])] # all combos of rows 0,2 and cols 0,2 -> 2x2 block

a = np.array([10, 20, 30, 40, 50])
mask = a > 25         # [False False  True  True  True]
a[mask]               # [30 40 50]
a[(a > 15) & (a < 45)]   # use & | ~ with parentheses, not and/or/not