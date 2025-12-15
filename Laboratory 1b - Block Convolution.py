from scipy.signal import fftconvolve
import numpy as np
import matplotlib.pyplot as plt

# Input signal
x = np.random.randn(1000)

# FIR filter (moving average)
h = np.ones(20)/20

# Block convolution using FFT
y_block = fftconvolve(x,h)

# Direct convolution for comparison
y_direct = np.convolve(x,h)

print("FFT-based block convolution length:", len(y_block))
print("Direct convolution length:", len(y_direct))

plt.plot(y_block, label="Block Convolution (FFT)")
plt.plot(y_direct, linestyle="--", label="Direct Convolution")
plt.legend()
plt.title("Block Convolution vs Direct Convolution")
plt.xlabel("n")
plt.ylabel("y[n]")
plt.show()
