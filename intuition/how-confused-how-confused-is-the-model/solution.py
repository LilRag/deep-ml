import numpy as np

def perplexity(chances):
    # chances: the chance the model gave each actual next word
    # return how confused it was, as "like choosing among k words"
    avg_nll = -np.mean(np.log(chances))
    return float(np.exp(avg_nll))