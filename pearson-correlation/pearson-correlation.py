import numpy as np

def pearson_correlation(X: list) -> np.ndarray:

    X = np.array(X)
    x_mean = np.mean(X, axis=0)
    x_std = np.std(X, axis=0, ddof=1) 

    res = np.zeros((X.shape[1], X.shape[1]))
    for i in range(X.shape[1]):
        for j in range(X.shape[1]):
            mtrx1 = X[:, i]
            mtrx2 = X[:, j]
            res[i,j] = np.cov(mtrx1, mtrx2)[0,1]/(x_std[i]*x_std[j])
    return res