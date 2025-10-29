import numpy as np
import math
# dim表示维度，sigma表示标准差，u和v是从正太分布中抽取的随机变量，step是莱维步长
def levy_hho(beta: object, dim: object) -> object:
    sigma = ((math.gamma(1+beta) / (beta * math.gamma(1 + beta) / 2)) * (math.sin(math.pi * beta / 2) / 2**((beta-1)/2) ))**(1/beta)
    # u = sigma * np.random.rand()
    # v = np.random.rand()
    # s = u / ( (abs(v))**(1/x) )
    u = np.random.normal(0, sigma ** 2, (1, dim))
    v = np.random.normal(0, 1, (1, dim))
    return u / (np.abs(v) ** (1 / beta))

def boundary_correction(k, low, up):
    if k > up:
        return up + np.random.rand() * ((up - k) / k) * up
    elif k < low:
        return low + np.random.rand() * np.abs(((low - k) / k) * low)
    else:
        return k