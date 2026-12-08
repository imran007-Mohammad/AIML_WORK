import numpy as np

#this is a random number generator used in diffrent programs

rng=np.random.default_rng()#Syntax

#Generates random number b/w 1 and 7
print(rng.integers(low=1,high=7,size=3))

#CONSTRAINTS:
#low--->min value
#high--->Max value
#size--->no of random numbers needed

#For 2d array of random numners:
print(rng.integers(low=1,high=100,size=(3,2)))
#size=(no of random no's needed,dimension needed)
#Default dimension taken=1

#seed ----> if we want to reproduce same result again and again
rng=np.random.default_rng(seed=1)

print(rng.integers(low=1,high=100,size=4))



#Generating random floating point number:

#To set seed--> np.random.seed(seed=1)
print(np.random.uniform(low=-1,high=1,size=(3,2)))


#TO shuffle an array
array=np.array([1,2,3,4,5])
rng=np.random.default_rng()
rng.shuffle(array)
print(array)#shuffles the array randomly

#Random choice
rng=np.random.default_rng()
fruits=np.array(["Apple","Banana","orange"])
fruit=rng.choice(fruits)
print(fruit)#Randomly selects a fruit from array

#For random choice of multiple values
rng=np.random.default_rng()
fruits=np.array(["Apple","Banana","orange"])
fruits=rng.choice(fruits,size=(1,2))
print(fruits)#Randomly selects a 2d array of fruits from array
