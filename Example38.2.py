import numpy as np
def Euclidean_distance(point1,point2):
    return np.linalg.norm(point1-point2)
point = (1,2)
point = (4,6)
distance = Euclidean_distance(point1,point2)
print("Euclidean_distance (Numpy) :",distance)