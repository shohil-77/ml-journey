import numpy as np

# Student data: [study_hours, sleep_hours, coffees]
inputs  = np.array([4, 5, 1])
weights = np.array([10, 2, 3])
bias    = 5

prediction = (inputs @ weights) + bias
print(prediction)