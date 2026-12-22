def linear_lr(step: int, total_steps: int, initial_lr: float, final_lr: float = 0.0, warmup_steps: int = 0) -> float:
    """
    Returns the learning rate as a float.
    """

    t = step
    W = warmup_steps
    n0 = initial_lr
    nf = final_lr
    T = total_steps
    
    if t<W and W>0:
        lr = n0 * (t / W)
    elif t>=W and t<T:
        lr = n0 + ((t - W)/(T - W) * (nf-n0))
    else:
        lr = nf

    return lr
        