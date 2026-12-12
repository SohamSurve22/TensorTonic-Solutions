import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    num=0

    for x in range(len(a)):
        num+=a[x]*b[x]

    d1=0
    d2=0
    for i in range(len(a)):
        d1+=(a[i])**2

    for i in range(len(b)):
        d2+=(b[i])**2

    d=((d1)**0.5) * (d2**0.5)

    if d==0:
        return 0
    else:
        return(num/d)