import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(vec1, vec2) -> float:
    return cosine_similarity([vec1], [vec2])[0][0]

def final_score(similarity, competitor_mentions=0):
    return similarity - 0.2 * competitor_mentions