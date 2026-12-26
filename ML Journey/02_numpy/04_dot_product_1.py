import numpy as np

prices = np.array([10, 50, 20])   # Chai, Samosa, Biscuit
qty    = np.array([2,  3,  1])    # Kitna liya

bill = prices @ qty
print(bill)   # (10*2) + (50*3) + (20*1) = 190