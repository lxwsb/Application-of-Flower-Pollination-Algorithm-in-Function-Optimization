import copy
import math
import time
from random import uniform

import numpy as np
import statistics

from numpy import arange

from optimizer import *
##from plot import Plot
##from standard_test_function import *

"""
ub 问题上界
lb 问题下界
n 种群数量
dim 种群维度
iters 迭代次数
fit 种群适应度函数（测试函数）
"""


def HFPA(ub, lb, n, dim, iters, fit, p_min, p_max):
    # 初始化种群
    # FPA算法在初始化花粉时不会考虑花粉是否相同的问题。它是一种基于植物传粉机制的启发式优化算法，其主要思想是通过模拟花粉在传粉过程中的行为来搜索最优解。因此，FPA算法会生成随机的初始花粉，并将其作为搜索空间中的起点，而不会考虑花粉之间的相似性或差异性。

    pollens = np.random.rand(n, dim) * (ub - lb) + lb
    # 花粉索引
    pollens_index = np.array([i for i in range(n)])

    # 计算花粉适应度
    fitness = np.array([fit(x) for x in pollens])

    fitness_sort = np.argsort(fitness)  # 返回大小顺序的索引值 第0个为最小元素的索引
    best_pollen = copy.deepcopy(pollens[fitness_sort[0]])
    worst_pollen = copy.deepcopy(pollens[fitness_sort[0]])
    best_fit = copy.deepcopy(fitness[fitness_sort[0]])
    worst_fit = copy.deepcopy(fitness[fitness_sort[0]])

    # 存储最优值, 画曲线用
    scores = np.zeros(iters)

    # 寻优
    for iter in range(iters):
        # 每次迭代重新获取一次排序，最大最小适应度
        fitness_sort = np.argsort(fitness)  # 返回大小顺序的索引值 第0个为最小元素的索引

        for i in range(len(pollens)):
            # 生成转换概率p
            # 随机扰动因子R 用 np.random.rand() 表示，范围为[0,1)
            R1 = uniform(0, 1)

            if R1 > 0.5:
                p = p_min + (p_max - p_min) * np.cos((np.pi / 2) * ((iter + 1) / iters))
            else:
                # 将10e-10添加到表达式中会增加一个非常小的值，这可能有助于避免计算机浮点数精度误差所导致的问题。
                p = p_min + (p_max - p_min) * (1 - (
                (np.linalg.norm(pollens[i] - best_pollen) / (np.linalg.norm(worst_pollen - best_pollen) + 1e-7))))

            # 继续生成扰动因子决定搜索方式

            if np.random.rand() < p:
                # R2 = uniform(0, 1)
                R2 = R1
                # 全局搜索
                if R2 < p:
                    a = 2 - 2 * (iter + 1) / iters  # 随着迭代次数从2递减到0

                    # a = 2 * (((1 - math.cos(iter * math.pi / iters)) / 2) * (0.1 - 1) + 1)
                    r1 = np.random.normal(loc=0, scale=1, size=1)
                    A = 2 * a * r1 - a
                    C = 2 * np.random.rand()
                    new_x = best_pollen - math.exp(A) * abs(C * best_pollen - pollens[i])
                else:
                    new_x = pollens[i] + levy_hho(dim=dim, beta=1.5) * (best_pollen - pollens[i])

                    # print(levy_hho(dim=dim, beta=1.5).shape)

                # 越界修正
                # pollens[i] = np.array([boundary_correction(k, lb, ub) for k in pollens[i]])
                # 越界处理
                new_x = np.clip(new_x, lb, ub)
                new_x = new_x.flatten()

                # 计算适应度并更新
                new_fit = fit(new_x)

                # 这里取适应度小的
                if new_fit < fitness[i]:
                    fitness[i] = new_fit
                    pollens[i] = copy.deepcopy(new_x)
                    if new_fit < best_fit:
                        best_fit = copy.deepcopy(new_fit)
                        best_pollen = copy.deepcopy(pollens[i])
            else:
                # 进入自花授粉
                omega = 0.5
                epsilon = np.random.rand()
                b = 2  # 对数螺旋形状的常量系数
                ll = -1 + 2 * np.random.rand()
                D1 = (pollens[fitness_sort[0]] - pollens[i])
                D2 = (pollens[fitness_sort[1]] - pollens[i])
                D3 = (pollens[fitness_sort[2]] - pollens[i])
                D = (D1 + D2 + D3) / 3
                pollen_i, pollen_j = pollens[np.random.choice(pollens_index, 2)]
                new_x = (pollens[i] + omega * epsilon * (pollen_j - pollen_i) + (1 - omega)
                         * np.exp(b * ll) * np.cos(2 * np.pi * ll) * D * levy_hho(dim=dim, beta=1.5))
                # 越界处理
                new_x = np.clip(new_x, lb, ub)
                new_x = new_x.flatten()
                # 计算适应度并更新
                new_fit = fit(new_x)


                if new_fit < fitness[i]:
                    fitness[i] = new_fit
                    pollens[i] = copy.deepcopy(new_x)
                    if new_fit < best_fit:
                        best_fit = copy.deepcopy(new_fit)
                        best_pollen = copy.deepcopy(pollens[i])
                    if new_fit > worst_fit:
                        worst_fit = copy.deepcopy(new_fit)
                        worst_pollen = copy.deepcopy(pollens[i])

        # print("第{}次迭代，最优值：{:.4e}".format(iter + 1, best_fit))
        scores[iter] = best_fit
    return best_fit, best_pollen, scores
