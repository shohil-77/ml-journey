import numpy as np

sales = np.array([
    [100, 50, 80],     # day 1
    [120, 60, 90],     # day 2
    [90, 40, 70]       # day 3
])

print(sales.shape)
print(sales.sum(axis = 0))
print(sales.sum(axis = 1))