# ...existing code...
import pandas as pd
import numpy as np


labels = ['a', 'b', 'c', 'd', 'e']
my_list = [1, 2, 5, 6, 7]
#print(pd.Series(labels))
#print(pd.Series(labels, index=my_list))

# --------------------
# NumPy examples
# --------------------

# 2D array and reshape
arr2 = np.arange(6).reshape(2, 3)
print("arr2:\n", arr2)

# Broadcasting (add a 1D row to each row of arr2)
b = np.array([10, 20, 30])
print("arr2 + b (broadcasted):\n", arr2 + b)

# Elementwise arithmetic
print("arr2 * 2:\n", arr2 * 2)

# Statistics
print("mean:", arr2.mean(), "sum by row:", arr2.sum(axis=1))

# Boolean indexing
mask = arr2 > 2
print("elements > 2:", arr2[mask])

# Random numbers (deterministic with seed)
np.random.seed(0)
r = np.random.randn(3, 3)
print("random 3x3:\n", r)

# Dot product / inner product
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])
print("dot(x, y):", np.dot(x, y))
# ...existing code...