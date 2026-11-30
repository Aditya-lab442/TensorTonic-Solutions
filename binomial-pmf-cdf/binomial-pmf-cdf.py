import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    temp = math.factorial(n) / (math.factorial(k)*math.factorial(n-k));
    pmf = temp*(p**k)*(1-p)**(n-k)
    cdf = 0
    for i in range(k+1):
        temp1 = math.factorial(n) / (math.factorial(i)*math.factorial(n-i));
        cdf += temp1*(p**i)*(1-p)**(n-i)
    return {"pmf":pmf,"cdf":cdf}
    pass