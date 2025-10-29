import copy
import math
import time
import numpy as np
import statistics
from optimizer import *
from standard_test_function import *
# 导入相应的库
import matplotlib.pyplot as plt
# 种群大小
N = 30
# 最大迭代次数
T = 100
# 转换概率
p_min = 0.2
p_max = 0.8

# 选择标准测试函数
f = Eggcrate
# 测试函数维度(根据选择的测试函数)
dim = 2
# 测试函数的自变量范围(根据选择的测试函数)
lb = -10
ub = 10

allrs = []

def calculate_std_dev(data):
    # 计算平均值
    mean = sum(data) / len(data)
    # print("mean:{}".format(mean))
    # 计算方差
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    # print("variance:{}".format(variance))
    # 计算标准差
    std = variance ** 0.5


def FPA():
    # 初始化种群
    # FPA算法在初始化花粉时不会考虑花粉是否相同的问题。它是一种基于植物传粉机制的启发式优化算法，其主要思想是通过模拟花粉在传粉过程中的行为来搜索最优解。因此，FPA算法会生成随机的初始花粉，并将其作为搜索空间中的起点，而不会考虑花粉之间的相似性或差异性。
    pollens = np.random.rand(N, dim) * (ub - lb) + lb
    temp = copy.copy(pollens)
    Diversity = np.array([])
    Difference = np.array([0])
    # 根据数组中的值绘制图形
    x=[i[0] for i in pollens]
    y=[i[1] for i in pollens]
    a,b=np.linspace(lb, ub, 30), np.linspace(lb, ub, 30)
    A,B=np.meshgrid(a,b)
    C=A**2+25*(np.sin(A))**2+B**2+25*(np.sin(B))**2
    #C=A**2+B**2
    ##plt.imshow(pollens, cmap='hot', interpolation='nearest')
    plt.title('FPA:initial')
    plt.scatter(x, y, s=50, c='b', cmap='hot', marker='*')
    #等高线
    #plt.figure()
    CS = plt.contour(A, B, C, levels=30, cmap='Blues_r')
    #plt.clabel(CS, inline=True, fontsize=10)
    plt.colorbar(CS)  # 添加颜色条

    plt.axis([lb, ub, lb, ub])
    plt.show()
    # 花粉索引
    pollens_index = np.array([i for i in range(N)])

    # 计算花粉适应度
    fitness = np.array([f(x) for x in pollens])

    fitness_sort = np.argsort(fitness)  # 返回大小顺序的索引值 第0个为最小元素的索引
    best_pollen = copy.deepcopy(pollens[fitness_sort[0]])
    best_fit = copy.deepcopy(fitness[fitness_sort[0]])

    # 寻优
    for itor in range(T):
        # 每次迭代重新获取一次排序，最大最小适应度
        fitness_sort = np.argsort(fitness)  # 返回大小顺序的索引值 第0个为最小元素的索引
        min_fit = fitness[fitness_sort[0]]  # 最小适应度（适应）
        max_fit = fitness[fitness_sort[len(fitness_sort) - 1]]  # 最大适应度（不适应）

        for i in range(len(pollens)):
            # 生成转换概率p
            p = np.random.rand()

            # 继续生成扰动因子决定搜索方式
            if np.random.rand() > p:
                # 全局搜索
                new_x = pollens[i] + levy_hho(1.5) * (best_pollen - pollens[i])
                # if np.random.rand() < p:
                #     a = 2 - 2 * (itor + 1) / T  # 随着迭代次数从2递减到0
                #     A = 2 * a * np.random.rand() - a
                #     C = 2 * np.random.rand()
                #     new_x = best_pollen - A * abs(C * best_pollen - pollens[i])
                # else:
                #     new_x = pollens[i] + levy_hho(1.5) * (best_pollen - pollens[i])

                # 越界修正
                # pollens[i] = np.array([boundary_correction(k, lb, ub) for k in pollens[i]])
                # 计算适应度并更新
                new_fit = f(new_x)
                if new_fit < fitness[i]:
                    fitness[i] = new_fit
                    pollens[i] = copy.deepcopy(new_x)
                    if new_fit < best_fit:
                        best_fit = copy.deepcopy(new_fit)
                        best_pollen = copy.deepcopy(pollens[i])
            else:
                # 进入自花授粉
                pollen_i, pollen_j = pollens[np.random.choice(pollens_index, 2)]
                new_x = pollens[i] + np.random.rand() * (pollen_j - pollen_i)
                # omega = 0.5
                # epsilon = np.random.rand()
                # b = 2 # 对数螺旋形状的常量系数
                # ll = -1 + 2 * np.random.rand()
                # D1 = (pollens[fitness_sort[0]] - pollens[i])
                # D2 = (pollens[fitness_sort[1]] - pollens[i])
                # D3 = (pollens[fitness_sort[2]] - pollens[i])
                # D = (D1 + D2 + D3) / 3
                #
                # new_x = (pollens[i] + omega * epsilon * (pollen_j - pollen_i) + (1 - omega)
                #          * np.exp(b * ll) * np.cos(2 * np.pi * ll) * D * levy_hho(1.5))

                # 越界修正
                # pollens[i] = np.array([boundary_correction(k, lb, ub) for k in pollens[i]])
                # 计算适应度并更新
                new_fit = f(new_x)
                if new_fit < fitness[i]:
                    fitness[i] = new_fit
                    pollens[i] = copy.deepcopy(new_x)
                    if new_fit < best_fit:
                        best_fit = copy.deepcopy(new_fit)
                        best_pollen = copy.deepcopy(pollens[i])

        #
        #print("第{}次迭代，最优值：{:.4e}".format(itor+1, best_fit))
        #

        if((itor+1)%5==0):
            allrs.append(best_fit)
        # print("第{}次迭代，最优值：{}".format(itor + 1, best_fit))
        #if(itor+1 == 1000):
         #   return best_fit

        if itor + 1 in [10, 30, 50, 80, 100]:
            x = [i[0] for i in pollens]
            y = [i[1] for i in pollens]
            ##plt.imshow(pollens, cmap='hot', interpolation='nearest')
            plt.xlabel('x')
            plt.ylabel('y')
            if max(x) - min(x) <= 1 or itor+1 in [100]:
                temp = 'FPA part:' + str(itor + 1)
                plt.title(temp)
                plt.scatter(x, y, s=100, c='b', cmap='hot', marker='*')
                plt.show()
            a, b = np.linspace(lb, ub, 30), np.linspace(lb, ub, 30)
            A, B = np.meshgrid(a, b)
            C=A**2+25*(np.sin(A))**2+B**2+25*(np.sin(B))**2
            #C = A ** 2 + B ** 2
            # 等高线
            # plt.figure()
            CS = plt.contour(A, B, C, levels=30, cmap='Blues_r')
            # plt.clabel(CS, inline=True, fontsize=10)
            plt.colorbar(CS)  # 添加颜色条
            plt.axis([lb, ub, lb, ub])
            temp = 'FPA:' + str(itor + 1)
            plt.title(temp)
            plt.scatter(x, y, s=100, c='b', cmap='hot', marker='*')
            plt.show()


if __name__ == "__main__":
    results = []
    runTimes = []
    a = time.time()
    for i in range(1):
        start_time = time.time()
        result = FPA()
        end_time = time.time()
        run_time = end_time - start_time
        runTimes.append(run_time)
        results.append(result)
    b = time.time()
    #print(allrs)
    #print(b-a)
    #print("最快时间：{:.5f}".format(min(runTimes)))
    #print("平均时间：{:.5f}".format(statistics.mean(runTimes)))

    # print(results)
    # print("最优值为：{:.3e}".format(min(results)))
    # print("平均值为：{:.3e}".format(statistics.mean(results)))
    # print("最大值为：{:.3e}".format(max(results)))
    # print("标准差为：{:.3e}".format(np.std(results)))
