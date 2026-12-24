import numpy as np

def entropy_node(y: list[int]) -> float:
    cnt = {}
    total = len(y)
    
    for i in range(total):
        if y[i] not in cnt:
            cnt[y[i]] = 1
        else:
            cnt[y[i]] += 1

    result = 0.0
    
    for key in cnt:
        p = cnt[key]/total
        result += p * np.log2(p)

    return -1*result