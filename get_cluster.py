import numpy as np
def get_centroids(X, labels, k):
    centroids = []
    for i in range(k):
        points = X[labels == i]
        centroid = np.mean(points, axis = 0)
        centroids.append(centroid)
    return np.array(centroids)
X = np.array([
    [1, 2],
    [1, 4],
    [1, 0],
    [10, 2],
    [10, 4],
    [10, 0]
])

labels = np.array([0, 0, 0, 1, 1, 1])   # cluster assignment
k = 2

centroids = get_centroids(X, labels, k)
print(centroids)