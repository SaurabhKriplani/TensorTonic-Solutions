import numpy as np

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """

    PE = []
    
    for pos in range(seq_len):
        hlp = []
        for i in range((d_model+1)//2):
            angle = pos/(base**(2*i/d_model))

            hlp.append(np.sin(angle))
            if len(hlp) < d_model:
                hlp.append(np.cos(angle))
        
        PE.append(hlp)

    return np.array(PE)