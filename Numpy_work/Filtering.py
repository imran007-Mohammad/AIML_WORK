import numpy as np

#Filtering--> Refers to the process of selecting elements
#             from an array that match a given condition

ages=np.array([[21,17,19,20,11,16,30,18,65],
               [39,22,15,99,18,19,20,21]])

teenagers=ages[ages<18] #using boolean indexing
print(teenagers)

#using boolean indexing --> we can preserve the existing array

adults=ages[ (ages>=18) & (ages<65)]
# used & because numpy follow c syntax
print(adults)

seniors=ages[ages>=65]
print(seniors)

even_ages=ages[ages%2==0]
print(even_ages)

odd_ages=ages[ages%2!=0]
print(odd_ages)


#USING WHERE FUNCTION
#syntax--->np.where(condition,array,replacement)
adults=np.where(ages>=18, ages, 0)
#Elements that don't match the condition are replaced bt relacement
print(adults)