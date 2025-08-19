import math


def distance(point_a, point_b):
    """Return the Euclidean distance between two points A and B."""
    return math.sqrt((point_a[0] - point_b[0]) ** 2 + (point_a[1] - point_b[1]) ** 2)
