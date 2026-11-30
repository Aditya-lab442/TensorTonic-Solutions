import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    ans = []
    j = 0
    for i in x:
        if i == 0:
            ans.append(1-p)
        else:
            ans.append(p)
    return {"pmf":ans,"mean":p,"variance":p*(1-p)}
    pass