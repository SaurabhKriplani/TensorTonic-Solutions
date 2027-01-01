import numpy as np

def information_gain(y: list, split_mask: list) -> float:
    """
    Returns the information gain as a float.
    """
    # Write code here
    y_arr = np.asarray(y)
    mask = np.asarray(split_mask, dtype=bool)
    
    n = y_arr.size
    n_left = int(mask.sum())
    n_right = n - n_left
    if n == 0 or n_left == 0 or n_right == 0:
        return 0.0

    _, inv = np.unique(y_arr, return_inverse=True)
    num_classes = int(inv.max()) + 1

    c_left = np.bincount(inv[mask], minlength=num_classes)
    c_right = np.bincount(inv[~mask], minlength=num_classes)
    c_parent = c_left + c_right

    def xlog2x(arr) -> float:
        a = np.asarray(arr)
        nz = a[a > 0]
        return float(np.sum(nz * np.log2(nz)))

    numerator = (
        xlog2x([n]) - xlog2x([n_left, n_right])
        + xlog2x(c_left) + xlog2x(c_right) - xlog2x(c_parent)
    )
    return float(numerator / n)