import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """

    x = np.array(x)
    
    erf = np.vectorize(math.erf)(x/(2**0.5))
    cdf = 0.5*(1+erf)
    gelu = x*cdf
    return gelu
            