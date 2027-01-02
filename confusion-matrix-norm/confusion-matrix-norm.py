import numpy as np

def confusion_matrix_norm(y_true: list, y_pred: list, num_classes: int | None = None, normalize: str = "none") -> np.ndarray:

    if num_classes is None:
        num_classes = max(max(y_true), max(y_pred)) + 1

    cm = np.zeros((num_classes, num_classes), dtype=int)

    for i in range(len(y_true)):
        cm[y_true[i]][y_pred[i]] += 1

    if normalize == "true":
        row_sum = cm.sum(axis=1, keepdims=True)
        cm = np.divide(cm, row_sum, out=np.zeros_like(cm, dtype=float), where=row_sum != 0)

    elif normalize == "pred":
        col_sum = cm.sum(axis=0, keepdims=True)
        cm = np.divide(cm, col_sum, out=np.zeros_like(cm, dtype=float), where=col_sum != 0)

    elif normalize == "all":
        total = cm.sum()
        if total != 0:
            cm = cm.astype(float) / total

    return cm