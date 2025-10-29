import matplotlib.pyplot as plt
import numpy as np

#from Sphere_data import FPA, BAFPA, DCFPA, HFPA
#from tablet_data import FPA, BAFPA, DCFPA, HFPA
#from Quartic_data import FPA, BAFPA, DCFPA, HFPA
#from bent_cigar_data import FPA, BAFPA, DCFPA, HFPA
from zakharov_data import FPA, BAFPA, DCFPA, HFPA
#from Sum_square_data import FPA, BAFPA, DCFPA, HFPA
#from Dixon_data import FPA, BAFPA, DCFPA, HFPA
#from Rosenbrock_data import FPA, BAFPA, DCFPA, HFPA
#from Step_data import FPA, BAFPA, DCFPA, HFPA
#from Eggcrate_data import FPA, BAFPA, DCFPA, HFPA
#from Bridge_data import FPA, BAFPA, DCFPA, HFPA
#from Drop_Wave_data import FPA, BAFPA, DCFPA, HFPA
#from michalewicz_data import FPA, BAFPA, DCFPA, HFPA
#from rastrigin_data import FPA, BAFPA, DCFPA, HFPA
#from griewank_data import FPA, BAFPA, DCFPA, HFPA
#from ackley_data import FPA, BAFPA, DCFPA, HFPA
#from styblinski_data import FPA, BAFPA, DCFPA, HFPA
#from Vincent_data import FPA, BAFPA, DCFPA, HFPA
#from Alpine_data import FPA, BAFPA, DCFPA, HFPA
#from Salomon_data import FPA, BAFPA, DCFPA, HFPA
# 生成示例数据
all_data = [FPA, BAFPA, DCFPA,HFPA]
labels=['FPA', 'BAFPA', 'DCFPA', 'HFPA']
colors = ['lightpink', 'lightblue', 'lightgreen', 'yellow']
fig, ax = plt.subplots()
# 创建箱线图
temp=ax.boxplot(
    x=all_data,         # 需要绘制的数据
    notch=True,         # 是否带有缺口，默认False
    # vert=True,          # 垂直排列箱线图，默认为True
    widths=0.3,         # 箱形宽度
    labels=labels,      # 箱形图的标签
    patch_artist=True,  # 是否为箱子填充颜色，默认为False
    medianprops={       # 设置中位线属性
        'linestyle': '-', 'color': 'r', 'linewidth': 1.5
    },
    # showmeans=True,     # 是否显示均值点，默认为False
    # meanline=True,      # 是否显示均值线，默认为False
    # meanprops={         # 设置均值点属性
    #     'marker': 'o', 'markersize': 7.5, 'markeredgewidth': 0.75, 'markerfacecolor': '#b7e1a1', 'markeredgecolor': 'r', 'color': 'k', 'linewidth': 1.5
    # },
    showfliers=False,    # 是否显示异常值，默认为True
    flierprops={        # 设置异常点属性
        'marker': '^', 'markersize': 6.75, 'markeredgewidth': 0.75, 'markerfacecolor': '#ee5500', 'markeredgecolor': 'k'
    },
    whiskerprops={      # 设置须的线条属性
        'linestyle': '--', 'linewidth': 1.2, 'color': '#480656'
    },
    capprops={
        'linestyle': '-', 'linewidth': 1.5, 'color': '#480656'
    },
)
for patch, color in zip(temp['boxes'], colors):
    patch.set_facecolor(color)

ax.grid(axis='y', color='gray', linestyle='--', linewidth=1)
ax.set_ylabel("fitness")
plt.title('f5')
# 显示图形
#plt.axis(lb,ub)
plt.show()