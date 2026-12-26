import numpy as np

marks = np.array([
    [70, 80, 90],   # Student 1
    [50, 60, 40]    # Student 2
])

print(marks.mean(axis = 1))
print(marks.mean(axis = 0))
print(marks.max())
print(marks * 1.05)