import numpy as np

def clip_gradients(g: list, max_norm: float) -> np.ndarray:

    g = np.array(g, dtype=float)

    l2 = np.sqrt(np.sum(np.square(g)))

    if l2 > max_norm:
        for idx in np.ndindex(g.shape):
            g[idx] = (g[idx] * max_norm) / l2

    return g