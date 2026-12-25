import numpy as np

def find(y: list) -> flaot:
    n = len(y)
    if n:
        dict = {}
        for i in range(n):
            if y[i] not in dict:
                dict[y[i]] = 1
            else:
                dict[y[i]] += 1
        hlp = 0
        for value in dict.values():
            hlp += np.square(value)
        res = hlp/n**2
        
        return res
        
    else:
        return 0

def gini_impurity(y_left: list, y_right: list) -> float:

    Nl = len(y_left)
    Nr = len(y_right)
    N = Nl+Nr

    G_Sl = 1-find(y_left)
    G_Sr = 1-find(y_right)

    if N:
        G_split = (Nl/N)*G_Sl + (Nr/N)*G_Sr
        return G_split
    else :
        return 0

