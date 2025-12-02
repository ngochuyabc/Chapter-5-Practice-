import numpy as np
arr2d = np. array ([[1,2,3] , [4,5,6] ])

max_value = np.max(arr2d , axis=1)
max_index = np.argmax(arr2d , axis=1)
print("Maximum Value in column =",max_index_row)
print("Index of maximum value =",max_index_row)


max_value_col = np.max(arr2d , axis=0)
max_index_col = np.argmax(arr2d , axis=0)
print("Maximum Value in column =",max_value_col)
print("Index of maximum value =",max_index_col)

