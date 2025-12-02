import numpy as np

arr_2D = mp.array([[1, 2, 3], [4, 5, 6]])

new_arr_2D = arr_2D.reshape( arr_2D,(2,3))
arr_1D = np.reshape(arr_2D, newshape=(6,0))

print("arr 2D: \n", arr_2D , arr_2D.shape)
print(" new array 2D : \n", new_arr_2D , new_arr_2D.shape)
print("array 1D: \n", arr_1D , arr_1D.shape)
