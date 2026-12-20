import numpy as np

def entropy_and_cross_entropy(P: list[float], Q: list[float]) -> tuple[float, float]:
    """
    Compute entropy of P and cross-entropy between P and Q.
    
    Args:
        P: True probability distribution
        Q: Predicted probability distribution
    
    Returns:
        Tuple of (entropy H(P), cross-entropy H(P,Q))
    """
    # Your code here
    # entropy of p 

    res1 = 0.0 
    res2 = 0.0

    for p in P:
        if p>0:
            res1 -= p*np.log(p)

    # cross entropy 

    for p,q in zip(P,Q):
        if p > 0:
            res2 -= p*np.log(q)

    return (float(res1),float(res2)) 