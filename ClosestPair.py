import numpy as np

#Brute force algorithm for clusters with less than 4 segments
def brute_force(cluster):
    min_dist = float('inf')
    closest_pair = None
    n = len(cluster)
    for i in range(n):
        for j in range(i + 1, n):
            d = np.linalg.norm(cluster[i][2] - cluster[j][2])
            #Compare between two current segments with min distance
            if d < min_dist:
                #Update min distance and closest pair
                min_dist = d
                closest_pair = (cluster[i], cluster[j])
    return closest_pair, min_dist

def find_closest_pair(cluster):
    if len(cluster) <= 3:
        return brute_force(cluster)

    #Divide cluster into two sub clusters
    mid = len(cluster) // 2
    left = cluster[:mid]
    right = cluster[mid:]

    #Find closest pair in each sub cluster
    left_pair, left_dist = find_closest_pair(left)
    right_pair, right_dist = find_closest_pair(right)

    #Find closest pair between left and right sub clusters
    cross_dist, cross_pair = float('inf'), None
    for left_series in left:
        for right_series in right:
            dist = np.linalg.norm(left_series[2] - right_series[2])
            if dist < cross_dist:
                #Update closest pair
                cross_dist = dist
                cross_pair = (left_series, right_series)

    #Return closest pair between left and right sub clusters
    if left_dist <= right_dist and left_dist <= cross_dist:
        return left_pair, left_dist
    elif right_dist <= left_dist and right_dist <= cross_dist:
        return right_pair, right_dist
    else:
        return cross_pair, cross_dist
