import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.array(x)
    variance = np.sum((x-np.mean(x))**2)/(len(x)-1)
    sd = variance**0.5
    return {"variance":variance,"standard_deviation":sd}
    # Write code here
    pass