import numpy as np

def q_learning_update(Q: list, s: int, a: int, r: float, s_next: int, alpha: float, gamma: float) -> np.ndarray:

    Q1 = np.array(Q, dtype=float, copy=True)
    
    y = r + gamma * max(Q1[s_next])
    Q1[s][a] = Q1[s][a] + alpha * (y - Q1[s][a])

    return Q1