from .features import pair
from .retrieval import candidates


def rank(query, hotels, weights):
    if len(weights) != 4 or min(weights) < 0 or abs(sum(weights)-1) > 1e-8:
        raise ValueError("Use four nonnegative weights summing to one")
    rows = []
    for h in candidates(query, hotels):
        parts = pair(query, h)
        score = sum(w*x for w,x in zip(weights, parts))
        rows.append((h[0], score, parts))
    return sorted(rows, key=lambda row: (-row[1], row[0]))
