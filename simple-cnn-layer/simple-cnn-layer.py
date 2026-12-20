import numpy as np

def conv2d(x: list, W: list, b: list) -> np.ndarray:
    """
    Returns the convolved batch as a floating-point NumPy array.
    """

    N, Cin, Height, Widht = x.shape
    Cout, _, KH, KW = W.shape

    OH = Height - KH + 1
    OW = Widht - KW + 1

    output = np.zeros((N, Cout, OH, OW), dtype=float)
    
    for n in range(N):
        for c in range(Cout):
            for i in range(OH):
                for j in range(OW):

                    total = 0

                    for d in range(Cin):
                        convo_region = x[n, d, i:i+KH, j:j+KW]
                        kernel = W[c, d]

                        total += np.sum(convo_region*kernel)

                    output[n, c, i, j] = total + b[c]

    return output