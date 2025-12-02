def manhattan_distance(point1,point2):
    return sum(abs(point1-point2)) for a,b zip(point1,point2)
point1 = (1,2)
point2 = ( 4,6)

distance  = manhattan_distance(point1,point2)
print("Manhattan Distance : ",distance)
