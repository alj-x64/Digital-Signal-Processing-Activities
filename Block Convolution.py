import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline

def block_convolution(x, h, block_size):
    N = len(x)
    M = len(h)
    y = np.zeros(N + M - 1)
    
    for i in range(0, N, block_size):
        x_block = x[i:i+block_size]
        y_block = np.convolve(x_block, h)
        y[i:i+len(y_block)] += y_block
    
    return y

def smooth_curve(x_vals, y_vals, points=200):
    xnew = np.linspace(min(x_vals), max(x_vals), points)
    spline = make_interp_spline(x_vals, y_vals, k=3)
    ynew = spline(xnew)
    return xnew, ynew


# Signals
x = np.array([1, 2, 3, 4, 5, 6, 7])
h = np.array([1, 10, 20, 30, 40, 50, 60])
block_size = 3

y = block_convolution(x, h, block_size)

# Smoothing
x_smooth, yx_smooth = smooth_curve(range(len(x)), x)
h_smooth, yh_smooth = smooth_curve(range(len(h)), h)
y_smooth, yy_smooth = smooth_curve(range(len(y)), y)

# Plot
plt.figure(figsize=(10,5))
plt.plot(x_smooth, yx_smooth, 'g', label='Impulse h')
plt.plot(h_smooth, yh_smooth, 'b', label='Input x')
plt.plot(y_smooth, yy_smooth, 'm', label='Block Convolution y')

plt.plot(range(len(x)), x, 'go', label='Input x')
plt.plot(range(len(h)), h, 'bo', label='Impulse h')
plt.plot(range(len(y)), y, 'mo', label='Block Convolution y')

plt.xlabel('Sample')
plt.ylabel('Amplitude')
plt.title('Block Convolution Visualization')
plt.legend()
plt.show()
