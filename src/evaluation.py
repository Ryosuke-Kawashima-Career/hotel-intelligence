from math import log2


def ndcg(ids, labels, k=3):
    def dcg(grades):
        return sum((2**grade-1)/log2(i+2) for i, grade in enumerate(grades[:k]))
    ideal = dcg(sorted(labels.values(), reverse=True))
    return dcg([labels[i] for i in ids])/ideal if ideal else 0.0
