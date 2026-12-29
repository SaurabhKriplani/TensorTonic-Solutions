import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:

    classes = max(y) + 1 if num_classes is None else num_classes

    lst = np.zeros((len(y), classes))

    for j, i in enumerate(y):
        lst[j, i] = 1.0

    return lst