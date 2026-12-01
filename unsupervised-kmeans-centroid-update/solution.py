import numpy as np


def kmeans_update_centroids(input, assignments, centroids):
    
    new_centroids = centroids.copy()

    k = centroids.shape[0]

    
    for cluster in range(k):

        
        points = input[assignments == cluster]

        
        if len(points) > 0:
            new_centroids[cluster] = points.mean(axis=0)

    return new_centroids
