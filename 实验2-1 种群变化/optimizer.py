import numpy as np
import math
# dim表示维度，sigma表示标准差，u和v是从正太分布中抽取的随机变量，step是莱维步长
def levy_hho(x):
    sigma = ((math.gamma(1+x) / (x * math.gamma(1 + x) / 2)) * (math.sin(math.pi * x / 2) / 2**((x-1)/2) ))**(1/x)
    u = sigma * np.random.rand()
    v = np.random.rand()
    s = u / ( (abs(v))**(1/x) )
    return ( x * math.gamma(x) * math.sin( math.pi * x / 2 ) / math.pi ) * ( 1 / s**(1+x) )

def boundary_correction(k, low, up):
    if k > up:
        return up + np.random.rand() * ((up - k) / k) * up
    elif k < low:
        return low + np.random.rand() * np.abs(((low - k) / k) * low)
    else:
        return k