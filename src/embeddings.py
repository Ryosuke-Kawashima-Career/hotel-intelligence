def cosine(a, b):
    # Binary bag-of-words vectors. Each distinct word is one dimension.
    x, y = set(a.lower().split()), set(b.lower().split())
    return len(x & y) / (len(x) * len(y)) ** 0.5 if x and y else 0.0
