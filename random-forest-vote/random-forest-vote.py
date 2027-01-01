def random_forest_vote(predictions: list) -> list:
    """
    Returns the majority-vote label for every sample.
    """
    result = []
    for votes in zip(*predictions):  # one column = every tree's vote for one sample
        mapx = {}
        for item in votes:
            mapx[item] = mapx.get(item, 0) + 1
        maxval = 0
        smallestval = None
        for key, value in mapx.items():
            if value > maxval or (value == maxval and key < smallestval):
                maxval = value
                smallestval = key
        result.append(smallestval)
    return result
