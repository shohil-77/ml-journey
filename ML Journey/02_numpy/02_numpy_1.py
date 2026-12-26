import numpy as np

temps = np.array([30, 32, 29, 35, 31])

f = (temps * 9/5) + 32

print(f)

print(temps.mean())
print(temps.min())
print(temps.max())
print(temps.shape)