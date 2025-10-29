import numpy as np

"""
# 设定参数
n = 50 # 种群大小
iters = 1000 # 最大迭代次数
p = 0.8 # 全局授粉的概率
lb = -1.28 # 每个维度的下限
ub = 1.28 # 每个维度的上限
"""


def BAFPA(ub, lb, n, dim, iters, fit, p=0.8):
    scores = []

    # 初始化花粉配子
    pollen = np.random.uniform(low=lb, high=ub, size=(n, dim))
    best_fitness = float('inf')  # 记录全局最优解
    best_pollen = None  # 记录全局最优解对应的花粉配子

    # 蝙蝠算法迭代
    for t in range(iters):
        for i in range(n):
            # 局部授粉
            A = np.copy(pollen)
            A[i] = np.random.uniform(lb, high=ub, size=(1, dim))
            if np.random.random() > p:
                # 全局授粉
                r = np.random.randint(n)
                # x = pollen[r] + np.random.uniform(low=-1, high=1, size=(dim,)) * abs(pollen[r] - pollen[i])
                x = pollen[r] + np.random.uniform(low=-1, high=1, size=(1, dim)) * abs(pollen[r] - pollen[i])
                x = x.flatten()
                if fit(x) < fit(pollen[i]):
                    pollen[i] = x
            else:
                # 局部授粉
                j = np.random.choice([idx for idx in range(n) if idx != i])
                x = (pollen[i] + pollen[j]) / 2
                x = x.flatten()
                if fit(x) < fit(pollen[i]):
                    pollen[i] = x

            # 更新全局最优解
            f = fit(pollen[i])
            if f < best_fitness:
                best_fitness = f
                best_pollen = pollen[i]

        # 记录本次迭代的全局最优解
        scores.append(best_fitness)

    return best_fitness, best_pollen, scores

