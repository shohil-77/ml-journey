import numpy as np

a = np.array([72, 85, 90])               # 1D: 3 numbers
b = np.array([[1, 2, 3], [4, 5, 6]])     # 2D: 2 rows, 3 columns

print(a.shape)   # (3,)      -> 3 items
print(b.shape)   # (2, 3)    -> 2 rows, 3 columns

print(a + 5)
print(a.mean())
print(a.sum())
print(a.min())
print(a.max())