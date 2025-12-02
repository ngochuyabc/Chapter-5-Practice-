import numpy as np
def manhattan_distance(point1,point2):
    return np.sum(np.abs(point1-point2))

point1 = (1,2)
point2 = (4,6)

distance = manhattan_distance(point1,point2)
print("Manhattan Distance : ",distance)