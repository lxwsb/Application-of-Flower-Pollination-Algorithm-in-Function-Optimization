import os
import time
import math
import numpy as np
import pandas as pd
from numpy import arange
from FPA import FPA
from DCFPA import DCFPA
from BAFPA import BAFPA
from HFPA import HFPA
from HDFPA import HDFPA
from HSFPA import HSFPA

from plot import Plot
from standard_test_function import *

if __name__ == '__main__':

    # 测试配置
    rounds = 24  # 测试次数
    interval = 6  # 每几次测试存储一次结果
    # 公共配置
    config = {
        'ub': 10,  # 问题上界
        'lb': -0.25,  #问题下界
        'iters': 1000,  # 迭代次数
        'n': 50,  # 种群大小
        'dim': 50,  # 测试函数维度(根据选择的测试函数)
        'fit': eval('Vincent'),

    }
    # FPA专用配置
    config_FPA = {
       'p': 0.8     # 转换概率p
    }
    # BAFPA专用配置
    config_BAFPA = {

    }
    # DCFPA专用配置
    config_DCFPA = {
        'u': 4,
        'p': 0.8  # 转换概率p
    }
    # HFPA专用配置
    config_HFPA = {
        'p_min': 0.2,
        'p_max': 0.8  # 转换概率p
    }
    # HDFPA专用配置
    config_HSFPA = {
        'p_min': 0.2,
        'p_max': 0.8  # 转换概率p
    }
    # HSFPA专用配置
    config_HDFPA = {
        'p_min': 0.2,
        'p_max': 0.8  # 转换概率p
    }
    project = 'runs'
    names = ['FPA', 'HDFPA', 'HSFPA', 'HFPA']
    results = {}
    save = True


    for func in names:
        print(f'------------------正在测试{func}--------------------')
        total = 0
        results[func] = {}
        results[func]['results'] = []
        results[func]['summary'] = {}
        round_best_fit = None
        round_worst_fit = None
        round_fits = []
        for i in range(rounds):
            print(('\n' + '%11s' * 5) %
                  ('Round', '测试函数', '用时', '最佳适应度', '迭代次数'))
            # 执行算法
            start = time.time()
            best_fit, best_pollen, scores = eval(f'{func}(**config,**config_{func})')

            end = time.time()

            # 算法结果统计
            spend = end - start
            total += spend
            round_fits.append(best_fit)
            if i == 0:
                round_best_fit = best_fit
                round_worst_fit = best_fit
            else:
                if best_fit < round_best_fit:
                    round_best_fit = best_fit
                if best_fit > round_worst_fit:
                    round_worst_fit = best_fit

            # 用于保存的结果
            if i % interval == 0:
                results[func]['results'].append({
                    'fit_func': config['fit'].__name__,
                    'round': i+1,
                    'dim': config['dim'],
                    'iters': config['iters'],
                    'best_fit': best_fit,
                    'best_pollen': best_pollen,
                    'scores': scores,

                })
            print(('%11s' + '%14s' + '%11.2gms' + '%14.4g'+'%14d') %
                  (f'{i+1}/{rounds}', config['fit'].__name__, spend, best_fit, config['iters']))

        # 结果汇总，速度，标准差，适应值区间
        average_time = total / rounds
        fit_std = np.std(round_fits)
        fit_mean = np.mean(round_fits)
        results[func]['summary'] = {
            'rounds': [rounds],
            'total_spend': [total],
            'average_spend': [average_time],
            'std': [fit_std],
            'mean': [fit_mean],
            'best_fit': [round_best_fit],
            'worst_fit': [round_worst_fit],
        }
        print(f'总计用时：{round(total,2)}s')
        print(f'平均用时：{round(average_time,2)}s')
        print(f'标准差：{fit_std}')
        print(f'平均适应度：{fit_mean}')
        print(f'最佳适应度：{round_best_fit}')
        ##print(f'最差适应度：{round_worst_fit}')
        if save:
            prefix = f"{project}{os.sep}{func}"
            if not os.path.exists(prefix):
                os.makedirs(prefix)
            speed_pd = pd.DataFrame(results[func]['summary'])
            results_pd = pd.DataFrame(results[func]['results'])
            speed_pd.to_csv(f'{prefix}{os.sep}summary.csv', index=False)
            results_pd.to_csv(f'{prefix}{os.sep}results.csv', index=False)

        print(f'--------------—--------———————————-—----------------')


    # 画图
    print(f'--------------绘图并保存结果----------------')

    x = arange(1, config['iters'] + 1, 1)
    intervals = int(rounds / interval)
    for i in range(intervals):
        plot = Plot(title=f'Comparation in interval {i + 1}',
                    x_label='iter',
                    y_label='Fitness')
        for func in names:
            plot(x=x, y=results[func]['results'][i]['scores'], label=func)
        if save:
            prefix = f"{project}{os.sep}plots"
            if not os.path.exists(prefix):
                os.makedirs(prefix)
            plot.save(f'{prefix}{os.sep}{i}.png')
        plot.show()