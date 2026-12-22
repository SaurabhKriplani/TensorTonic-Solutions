def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    
    n = len(categories)
    itemCt = {}
    itemSum = {}
    
    for i in range(n):
        cat = categories[i]
        if cat not in itemCt:
            itemCt[cat] = 0
            itemSum[cat] = 0
        itemCt[cat] += 1
        itemSum[cat] += targets[i]

    mean = {}
    
    for cat in itemCt:
        mean[cat] = itemSum[cat]/itemCt[cat]
    result = []
    for cat in categories:
        result.append(float(mean[cat]))

    return result
        