import copy
import math
import time
import numpy as np
import statistics
from optimizer import *
from standard_test_function import *

"""
# 种群大小
N = 50
# 最大迭代次数
T = 1000
# 转换概率
P = 0.8




# 选择标准测试函数
fit = Quartic
# 测试函数维度(根据选择的测试函数)
dim = 30
# 测试函数的自变量范围(根据选择的测试函数)
lb = -1.28
ub = 1.28
"""


# u = 4
# max_w = 0.95
# min_w = 0.4
# allrs = []

def init_dcfpa1(x):
    newx = x
    x_min = min(x)
    x_max = max(x)
    for i in range(len(x)):
        newx[i] = (newx[i] - x_min) / (x_max - x_min)
    return newx


def init_dcfpa2(x, u):
    newx = x
    for i in range(len(x) - 1):
        newx[i + 1] = u * newx[i] * (1 - newx[i])
    return newx


def init_dcfpa3(x):
    newx = x
    x_min = min(x)
    x_max = max(x)
    for i in range(len(x)):
        newx[i] = x_min + newx[i] * (x_max - x_min)
        if newx[i] == 0:
            newx[i] = np.random.rand()
        if newx[i] == 1:
            newx[i] = np.random.rand()
    return newx


def DCFPA(n, dim, iters, fit, p, u, ub=None, lb=None):
    pollens = np.random.rand(n, dim)

    # 归一化处理
    for i in range(len(pollens)):
        pollens[i] = init_dcfpa1(pollens[i])

    for i in range(len(pollens)):
        pollens[i] = init_dcfpa2(pollens[i], u=u)

    for i in range(len(pollens)):
        pollens[i] = init_dcfpa3(pollens[i])

    pollens_index = np.array([i for i in range(n)])
    # 计算适应度
    fitness = np.array([fit(x) for x in pollens])

    fitness_sort = np.argsort(fitness)  # 返回大小顺序的索引值 第0个为最小元素的索引
    best_pollen = copy.deepcopy(pollens[fitness_sort[0]])
    best_fit = copy.deepcopy(fitness[fitness_sort[0]])
    scores = []

    # print(best_fit)
    # g = np.where(fitness == best_fit)
    g = np.argmin(fitness)
    gs = []
    # w_max = -1
    # w_min = 9999

    # 寻优
    for itor in range(iters):

        # fitness_sort = np.argsort(fitness)  # 返回大小顺序的索引值 第0个为最小元素的索引
        # min_fit = fitness[fitness_sort[0]]  # 最小适应度（适应）
        # max_fit = fitness[fitness_sort[len(fitness_sort) - 1]]  # 最大适应度（不适应）

        best_fit = min(fitness)
        m_g = np.argmin(fitness)
        gs.append(m_g)

        for i in range(len(pollens)):
            if np.random.rand() < p:
                # 全局

                W = np.random.uniform(1, 30)  # 需要改进

                new_x = W * pollens[i] + levy_hho(1.5, dim=dim) * (g - pollens[i]) + levy_hho(1.5, dim=dim) * (
                            m_g - pollens[i])
                new_x = new_x.flatten()
                new_fit = fit(new_x)
                if new_fit < fitness[i]:
                    fitness[i] = new_fit
                    pollens[i] = copy.deepcopy(new_x)
                    if new_fit < best_fit:
                        best_fit = copy.deepcopy(new_fit)
                        best_pollen = copy.deepcopy(pollens[i])

            else:
                pollen_i, pollen_j = pollens[np.random.choice(pollens_index, 2)]
                new_x = pollens[i] - np.random.rand() * (pollen_j - pollen_i)
                new_fit = fit(new_x)
                if new_fit < fitness[i]:
                    fitness[i] = new_fit
                    pollens[i] = copy.deepcopy(new_x)
                    if new_fit < best_fit:
                        best_fit = copy.deepcopy(new_fit)
                        best_pollen = copy.deepcopy(pollens[i])

            kexi = (1 / math.pi) * (1 / (1 + np.random.rand() ** 2))

            new_x = best_pollen + best_pollen * kexi
            new_fit = fit(new_x)
            if new_fit < fitness[i]:
                fitness[i] = new_fit
                pollens[i] = copy.deepcopy(new_x)
                if new_fit < best_fit:
                    best_fit = copy.deepcopy(new_fit)
                    best_pollen = copy.deepcopy(pollens[i])
        # print("第{}次迭代，最优值：{:.4e}".format(itor + 1, best_fit))
        scores.append(best_fit)

    return best_fit, best_pollen, scores


if __name__ == "__main__":
    # for i in range(1):
    start_time = time.time()
    best_fit, best_pollen, scores = DCFPA(n=50,
                                          dim=30,
                                          iters=200,
                                          fit=Quartic,
                                          p=0.8,
                                          u=4)

    print("最优值为：{:.3e}".format(best_fit))
    # print("平均值为：{:.3e}".format(statistics.mean(results)))
    # print("最大值为：{:.3e}".format(max(results)))
    # print("标准差为：{:.3e}".format(np.std(results)))
