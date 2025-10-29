import numpy as np
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
fig=plt.figure(1)
ax=Axes3D(fig)
x1=np.arange(-10,10,0.2)
x2=np.arange(-10,10,0.2)
X1,X2=np.meshgrid(x1,x2)
F=X1**2+X2**2
ax.plot_surface(X1,X2,F,rstride=1,cstride=1,cmap=plt.get_cmap('rainbow'))
plt.show()
