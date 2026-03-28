import numpy as np

array = np.array([[1,2,3,4],
                  [5,6,7,8],
                  [9,10,11,12],
                  [13,14,15,16]])

# array [start:end:step]  step means skip 

# rows

# print(array[0:4:2])  #[[ 1  2  3  4]
#                        [ 9 10 11 12]]


# columns

# print(array[:,0])   # prints first column start with 0 

# print (array[0:2,0:3])  # 2 first rows and 3 columns first

print ( array [0:2:2,0:1])

