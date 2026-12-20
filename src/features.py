from math import radians, sin, cos, asin, sqrt, exp
from .embeddings import cosine


def distance(a, b):
    x, y, u, v = map(radians, [a[3], a[4], b[3], b[4]])
    h = sin((x-u)/2)**2 + cos(x)*cos(u)*sin((y-v)/2)**2
    return 12742 * asin(sqrt(min(1, h)))


def pair(a, b):
    x, y = set(a[5]), set(b[5])
    if min(a[2], b[2]) <= 0:
        raise ValueError("Prices must be positive")
    return (exp(-distance(a,b)/2), min(a[2], b[2])/max(a[2], b[2]),
            len(x & y)/len(x | y) if x or y else 0, cosine(a[6], b[6]))
