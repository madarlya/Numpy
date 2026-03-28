import numpy as np

# array = np.array('a')   # 0 dimensional
# print(array.ndim)   # no of dimensional
# array = np.array(['a','b','c'])   # 1 dimensional
# array = np.array([['a','b','c'],
#                   ['d','e','f'],
#                   ['g','h','i']])
# print(array.ndim)                   # 2 dimensional

array = np.array([[['a','b','c'],['d','e','f'], ['g','h','i']],
                  [['j','k','l'],['m','n','o'], ['-','z','p']],
                  [['q','r','s'],['t','u','v'], ['w','x','y']],])
# print(array.shape)

# print(array[0][1][0])

wolrld = array [1,2,2]+array[2,0,1]
print(wolrld)