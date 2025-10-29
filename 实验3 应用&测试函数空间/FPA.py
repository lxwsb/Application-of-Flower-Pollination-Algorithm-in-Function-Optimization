import copy
from optimizer import *

#from standard_test_function import *


def calculate_std_dev(data):
    # 计算平均值
    mean = sum(data) / len(data)
    # print("mean:{}".format(mean))
    # 计算方差
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    # print("variance:{}".format(variance))
    # 计算标准差
    std = variance ** 0.5


def FPA(ub, lb, n, dim, iters, fit, p=0.8):
    # FPA算法在初始化花粉时不会考虑花粉是否相同的问题。它是一种基于植物传粉机制的启发式优化算法，
    # 其主要思想是通过模拟花粉在传粉过程中的行为来搜索最优解。
    # 因此，FPA算法会生成随机的初始花粉，并将其作为搜索空间中的起点，而不会考虑花粉之间的相似性或差异性。
    """
    :param ub: 问题上界
    :param lb: 问题下界
    :param n: 种群大小
    :param dim: 个体维度数
    :param iters:  最大迭代次数
    :param fit: 测试函数（适应度函数）
    :param p: 开关概率
    :return: 种群最佳适应度，最佳个体，每次迭代的最佳适应度

    """
    # 初始化种群
    # pollens = init_pollens
    pollens = np.random.rand(n, dim) * (ub - lb) + lb

    # 花粉索引
    pollens_index = np.array([i for i in range(n)])

    # 计算花粉适应度
    fitness = np.array([fit(x) for x in pollens])

    fitness_sort = np.argsort(fitness)  # 返回大小顺序的索引值 第0个为最小元素的索引
    best_pollen = copy.deepcopy(pollens[fitness_sort[0]])
    best_fit = copy.deepcopy(fitness[fitness_sort[0]])

    # 存储最优值, 画曲线用
    scores = np.zeros(iters)

    # 寻优
    for iter in range(iters):

        for i in range(len(pollens)):

            # 继续生成扰动因子决定搜索方式
            # 如果随机数小于开关概率
            if np.random.rand() < p:
                # 全局搜索
                new_x = pollens[i] + levy_hho(dim=dim, beta=1.5) * (best_pollen - pollens[i])
                new_x = np.clip(new_x, lb, ub)  # 越界处理
                new_x = new_x.flatten()

                # 计算适应度并更新
                new_fit = fit(new_x)
                if new_fit < fitness[i]:
                    fitness[i] = new_fit
                    pollens[i] = copy.deepcopy(new_x)
                    if new_fit < best_fit:
                        best_fit = copy.deepcopy(new_fit)
                        best_pollen = copy.deepcopy(pollens[i])
            # 否则局部搜索
            else:
                # 进入自花授粉
                pollen_i, pollen_j = pollens[np.random.choice(pollens_index, 2)]
                new_x = pollens[i] + np.random.rand() * (pollen_j - pollen_i)
                new_x = np.clip(new_x, lb, ub)  # 越界处理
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

        scores[iter] = best_fit
    return best_fit, best_pollen, scores


