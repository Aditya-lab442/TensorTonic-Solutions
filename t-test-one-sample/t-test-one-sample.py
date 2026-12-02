import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    temp =  np.sum((x-np.mean(x))**2)
    s = (temp / (len(x) - 1)) ** 0.5

    t = (np.mean(x) - mu0) / (s / (len(x)**0.5))
    return t
    pass