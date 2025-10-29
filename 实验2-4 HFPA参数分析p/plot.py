from matplotlib import pyplot as plt


class Plot:
    def __init__(self, title, x_label, y_label):
        self.plt = plt
        self.plt.figure(1)
        self.plt.title(title, fontsize='large')
        self.plt.xlabel(x_label, fontsize='medium')
        self.plt.ylabel(y_label, fontsize='medium')

    def __plot__(self, mplt, x, y, label):
        # 绘制适应度曲线
        mplt.plot(x, y, linestyle='-.', marker='*', markersize=0.5, linewidth=0.7, label=label)
        mplt.grid()
        mplt.legend()
        return plt

    def show(self):
        self.plt.show()

    def __call__(self, x, y, label):
        self.plt = self.__plot__(self.plt, x, y, label=label)

    def save(self, path):
        self.plt.savefig(path)
