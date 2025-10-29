import numpy as np
from decimal import Decimal, getcontext
import math

def Div(x):
    temp=0
    for i in range(len(x)):
        temp+=x[i]
    temp/=len(x)
    sum=0
    maxn=0
    for i in range(len(x)):
        sum+=(x[i]-temp)**2
        #maxn=np.max(maxn,x[i]-temp)
    sum=np.sqrt(sum)/len(x)
    x.sort()
    result=sum/x[-1]
    return result

def Dif(x1,x2,ub,lb):
    R=(ub-lb)/2
    N=len(x1)
    temp=0
    for i in range(len(x1)):
        temp+=(x2[i]-x1[i])**2
    return np.sqrt(temp)/(R*N)

# 单峰函数1
def Sphere(x):
    # 返回数组内所有数据的平方和
    fitness = np.sum(np.square(x))
    return fitness
# 单峰函数2
def tablet(x):
    n = len(x)
    return (10**4) * x[0]**2 + np.sum(x[1:]**2)
# 单峰函数3
def Quartic(x):
    result = 0
    for i in range(len(x)):
        result += (i+1) * x[i]**4
    return result
# 单峰函数4
def bent_cigar(x):
    return np.sum(np.square(x[1:])) * 10**6 + x[0]**2
# 单峰函数5
def zakharov(x):
    n = len(x)
    term1 = sum([x[i]**2 for i in range(n)])
    term2 = sum([0.5*(i+1)*x[i] for i in range(n)])
    term3 = sum([0.5*(i+1)*x[i] for i in range(n)])**2
    return term1 + term2 + term3
# 单峰函数6
def Sum_square(x):
    result = 0
    for i in range(len(x)):
        result += (i+1) * x[i]**2
    return result
# 单峰函数7
def Dixon(x):
    result=(x[0]-1)**2
    for i in range(1,len(x)):
        result+=(i+1)*((2*x[i]**2-x[i-1])**2)
    return result
# 单峰函数8
def Rosenbrock(x):
    result=0
    for i in range(1,len(x)):
        result+=100*(x[i]-x[i-1]**2)**2+(x[i-1]-1)**2
    return result
# 单峰函数9
def Step(x):
    result=0
    for i in range(len(x)):
        result+=np.floor(x[i]+0.5)**2
    return result

# 多峰函数1
def Eggcrate(x):
    result = 0
    for i in range(len(x)):
        result += x[i]**2+25*(np.sin(x[i]))**2
    return result
# 多峰函数2
def Bridge(x):
    result=0.7129-np.sin(Sphere(x))/np.sqrt(Sphere(x))
    temp=0
    for i in range(len(x)):
        temp+=0.5*np.cos(2*math.pi*x[i])
    return result-np.exp(temp)
# 多峰函数3
def Drop_Wave(x):
    result=-(1+np.cos(12*np.sqrt(Sphere(x))))/(0.5*Sphere(x)+2)
    return result
# 多峰函数4
def michalewicz(x, m=10):
    result = 0
    for i in range(len(x)):
        xi = x[i]
        result += -math.sin(xi) * math.pow(math.sin((i+1)*math.pow(xi,2)/math.pi), 2*m)
    return result
# 多峰函数5
def rastrigin(x, A=10):
    n = len(x)
    getcontext().prec = 200  # 设置精度为50位
    result = Decimal(A*n) + np.sum(
        [Decimal(x[i])**2 - Decimal(A)*Decimal(np.cos(2*np.pi*x[i])) for i in range(n)])
    return float(result)
# 多峰函数6
def griewank(x):
    n = len(x)
    x = [Decimal(str(x[i])) for i in range(n)]
    getcontext().prec = 200
    sum_ = Decimal(0)
    prod_ = Decimal(1)
    for i in range(n):
        sum_ += x[i]**2 / Decimal(4000)
        prod_ *= Decimal(math.cos(x[i] / Decimal(math.sqrt(i+1))))  # 将 prod_ 转换为 Decimal 类型
    result = sum_ - prod_ + Decimal(1)
    return float(result)
# 多峰函数7
def ackley(x):
    n = len(x)
    sum_sq_term = -20 * np.exp(-0.2 * np.sqrt(np.sum(x ** 2) / n))
    cos_term = -np.exp(np.sum(np.cos(2 * np.pi * x)) / n)
    return sum_sq_term + cos_term + 20 + np.exp(1)
# 多峰函数8
def styblinski(x):
    n = len(x)
    x = [Decimal(str(x[i])) for i in range(n)]
    getcontext().prec = 200
    term1 = Decimal(0)
    term2 = Decimal(0)
    for i in range(n):
        term1 += x[i]**4 - Decimal(16) * x[i]**2 + Decimal(5) * x[i]
        term2 += 0
    result = term1 / Decimal(2) + term2 / Decimal(2) * Decimal(n)
    return float(result)
# 多峰函数9
def Vincent(x):
    result=0
    for i in range(len(x)):
        result+=-np.sin(10*np.log(x[i]))
    return result
# 多峰函数10
def Alpine(x):
    result = 0
    for i in range(len(x)):
        result += np.abs(x[i]*(0.1+np.sin(x[i])))
    return result
# 多峰函数11
def Salomon(x):
    result = 1
    result+=0.1*Sphere(x)-np.cos(2*math.pi*np.sqrt(Sphere(x)))
    return result
