
from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:

    # Mean
    total = 0
    for i in range(len(x)):
        total += x[i]

    mean = total / len(x)

    # Median
    x.sort()
    n = len(x)

    if n % 2 == 0:
        median = (x[n//2 - 1] + x[n//2]) / 2
    else:
        median = x[n//2]

    # Mode
    count = Counter(x)
    mode = count.most_common(1)[0][0]

    return {
        "mean": mean,
        "median": median,
        "mode": mode
    }


