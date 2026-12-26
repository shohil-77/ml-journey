import numpy as np

marks = np.array([
    [80, 90],
    [70, 85],
    [60, 75]
])

print(marks.shape)
print(marks.mean())
print(marks + 5)
print(marks.mean(axis = 0))
print(marks.mean(axis = 1))
