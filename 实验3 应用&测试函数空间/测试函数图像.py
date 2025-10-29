import numpy as np
import math
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
fig=plt.figure(1)
ax=Axes3D(fig)
lb,ub=-600,600
x1=np.arange(lb,ub,1)
x2=np.arange(lb,ub,1)
X1,X2=np.meshgrid(x1,x2)
#单峰
Sphere=X1**2+X2**2
tablet=(10**4)*(X1**2)*Sphere
zakharov=Sphere+(0.5*1*X1+0.5*2*X2)**2+(0.5*1*X1+0.5*2*X2)**4
Quartic=X1**4+2*X2**4
Sum_square=X1**2+2*X2**2
bent_cigar=X1**2+(10**6)*Sphere
rastrigin=Sphere+10*2-10*np.cos(2*math.pi*X1)-10*np.cos(2*math.pi*X2)
griewank=1+Sphere/4000-np.cos(X1/math.sqrt(1))*np.cos(X2/math.sqrt(2))
ackley1=40+2*np.exp(1)
ackley2=0.2*np.sqrt(Sphere/2)
ackley3=np.exp(np.cos(2*math.pi*X1)/2+np.cos(2*math.pi*X2)/2)
ackley=ackley1-20*np.exp(-ackley2-ackley3)
styblinski=(X1+X2**2-16*Sphere+5*X1+5*X2)/2
michalewicz=-np.sin(X1)*((np.sin((X1**2)/math.pi))**20)-np.sin(X1)*((np.sin((2*X2**2)/math.pi))**20)
Alpline=abs(X1*(0.1+np.sin(X1))+X2*(0.1+np.sin(X2)))
Eggcrate=Sphere+25*(np.sin(X1))**2+25*(np.sin(X2))**2
Salomon=1+0.1*Sphere-np.cos(2*math.pi*np.sqrt(Sphere))
Dixon=(X1-1)**2+(1+1)*((2*X2**2-X1)**2)
Bridge=0.7129-np.sin(Sphere)/np.sqrt(Sphere)-np.exp(0.5*(np.cos(2*math.pi*X1)+np.cos(2*math.pi*X2)))
Rosenbrock=(X1-1)**2+100*(X2-X1**2)**2
Step=np.floor(X1+0.5)**2+np.floor(X2+0.5)**2
Drop_Wave=-(1+np.cos(12*np.sqrt(Sphere)))/(0.5*Sphere+2)
Vincent=-np.sin(10*np.log(X1))-np.sin(10*np.log(X2))
ax.plot_surface(X1,X2,griewank,rstride=1,cstride=1,cmap=plt.get_cmap('rainbow'))
plt.xlabel('x')
plt.ylabel('y')
ax.set_zlabel('f15(x,y)')
plt.show()
