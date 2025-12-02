import math
def Euclidean_distance(point1,point2):
    return math.sqrt((point1[0]-point2[0])**2 + (point1[1]-point2[1])**2)
point1 = (1,2)
point2 = (4,6)

distance = Euclidean_distance(point1,point2)
print("Euclidean_distance :",distance)
