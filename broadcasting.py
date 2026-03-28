import numpy as np

# Broadcasting allows Numpy to perform operations on array 
# with different shapes by vertually expanding
# so they match the larger arrays shape 

# The dimension have the same size 
# or 
# one of the dimensions has a size of 1  

array1 = np.array([[1,2,3,4]])
array2 = np.array([[1],[2],[3],[4]])

print(array1.shape)
print(array2.shape)

print (array1 * array2)