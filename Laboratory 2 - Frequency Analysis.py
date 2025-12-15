import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sig

def gen_square_wave(N, DCyc, A):
    n = np.arange(N)            #time index vector from 0 to N-1
    L = int(round(DCyc * N))    #number of high samples derived from the duty cycle and the number of samples
    xn = np.zeros(N)    #zero vector of length N
    if L > 0:           #if the number of high samples is greater than 0
        xn[:L] = A      #then the first L elements of xn are set to A
    return xn, n        #return the zero vector and the time index vector


L = 5
N = 20
A = 1

DCyc = L/N

xn, n = gen_square_wave(N, DCyc, A)

plt.plot(n, xn)
plt.xlabel('n')
plt.ylabel('x[n]')
plt.title('Square Wave')
plt.text(x = 0, 
         y = 0, 
         fontsize=10, 
         s="DCycle = " + str(DCyc))
plt.show()


