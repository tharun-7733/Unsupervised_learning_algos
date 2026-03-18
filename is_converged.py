import numpy as np
def _is_Converged(oldCentroids, newCentroids, tol=1e-4):
    distances = np.abs(oldCentroids - newCentroids)
    return np.all(distances < tol)

old_centroids = np.array([[1.0, 2.0], [10.0, 2.0]])
new_centroids = np.array([[1.00001, 2.00001], [10.00002, 2.00001]])

print(_is_Converged(old_centroids, new_centroids))