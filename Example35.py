import numpy as np

arr = np.array([1,2,3,4,5])
result = np.where(arr > 2 )
print("Position of element greater than 2 :", result)
print("The value of the element at the found position is :", arr[result])
