import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    X = np.array(X)

    mean = np.mean(X, axis=0)
    X_centered = X - mean

    covariance = (X_centered.T @ X_centered) / (X.shape[0] - 1)

    std = np.std(X, axis=0, ddof=1)

    return covariance / np.outer(std, std)
    pass