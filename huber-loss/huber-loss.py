import numpy as np

def calc(e, delta):
    return 0.5*e**2 if (e <= delta) else delta*e - 0.5*delta**2

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:

    y_true = np.array(y_true)
    y_pred = np.array(y_pred)

    e = abs(y_true - y_pred)

    L = np.mean(np.vectorize(calc)(e, delta))

    return L