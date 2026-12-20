def candidates(query, hotels):
    return [h for h in hotels if h[0] != query[0] and h[1] == query[1]]
