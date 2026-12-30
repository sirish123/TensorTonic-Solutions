import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    mapx = {}
    for item in y:
        mapx[item] = mapx.get(item, 0) + 1
    a = len(y)
    answer = 0.0
    for item in mapx:
        x= mapx[item]
        ratio = float(x/a)
        answer += float(ratio*np.log2(ratio)*-1)

    return answer