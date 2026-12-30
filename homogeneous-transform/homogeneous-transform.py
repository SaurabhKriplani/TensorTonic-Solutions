import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:

    T = np.array(T)
    points = np.array(points)

    if points.ndim == 1:
        points = points.reshape(1, -1)
    m, n = points.shape

    points = np.column_stack((points, np.ones(m)))

    res = points @ T.T

    if res.shape[0] == 1:
        return res[0, :3]

    return res[:, :3]