import numpy as np

def streaming_minmax(D: int, batches: list, eps: float = 1e-8) -> dict:

    minimum = np.full(D, float('inf'))
    maximum = np.full(D, float('-inf'))

    normalized_batches = []

    for batch in batches:

        batch = np.array(batch, dtype=float)
        m, n = batch.shape

        for j in range(D):
            for i in range(m):
                maximum[j] = max(maximum[j], batch[i][j])
                minimum[j] = min(minimum[j], batch[i][j])

        normalized = np.zeros((m, D))

        for j in range(D):
            for i in range(m):
                normalized[i][j] = (
                    batch[i][j] - minimum[j]
                ) / max(maximum[j] - minimum[j], eps)

        normalized_batches.append(normalized)

    return {
        "normalized_batches": normalized_batches,
        "min": minimum,
        "max": maximum
    }