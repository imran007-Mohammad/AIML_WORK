import numpy as np

# I.SCALAR ARTHEMETICS
array=np.array([1,2,3])

#Adding each value one
print(array+1)

#Subracting from values in array
print(array-1)

#Some more Basic Scalar Operations
print(array*10)
print(array/10)
print(array//2)
print(array**2)

#II. VECTORISED ARTHEMETIC FUNCTIONS

#1.Square root the values
print(np.sqrt(array))

#2.Rounding values
print(np.round(array))

#3.To specifically Round up
print(np.ceil(array))

#4.To specifically Round Down
print(np.floor(array))

#Built-in Constants
print(np.pi)  #3.14....

#EXCERSICE 
radii=np.array([1,2,3])
#Converting this radii array to arrea of circle 
#area of circle--->pi*(raidus)^2

area=np.round(np.pi*(radii**2)) #Finding area and roinding it..
print(area)


#ELEMENT WISE ARTHEMETICS
 
array1=np.array([1,2,3])
array2=np.array([4,5,6])
print(array1 + array2) #Individual Element Adding
#Similarly:
print(array1-array2)
print(array1*array2)
print(array1/array2)
print(array1//array2)
print(array1**array2)


#IV. COMPARISON OPERATORS
scores=np.array([91,55,100,73,82,64])

#Compare it ---> Will return boolean Array

print(scores == 100) #Checking with Each element with 100
#it return [false,false,true,false,false,false]

#similarly,
print(scores>=60)

#Select scores less than 60 and assing them to zero
scores[scores<60]=0
print(scores)

#THIS IS ALSO A TYPE OF FILTERING