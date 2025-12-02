import numpy as np

from Example7 import original_array

original_array = np.array([[1,2,3],[4,5,6],[7,8,9]])

new_array1 = np.delete(original_array,0,axis=0)
new_array2 = np.delete(original_array,0,axis=0)