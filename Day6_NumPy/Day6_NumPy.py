
import numpy as np

# 1. Create a 1D array
a = np.array([10, 20, 30, 40])

print("1D Array:", a)

# 2. Create a 2D array
b = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("\n2D Array:")
print(b)

# 3. Array properties
print("\nDimensions:", b.ndim)
print("Shape:", b.shape)
print("Size:", b.size)
print("Data type:", b.dtype)

# 4. Zeros and ones
print("\nZeros:")
print(np.zeros((2, 3)))

print("\nOnes:")
print(np.ones((3, 2)))

# 5. arange
print("\nArange:")
print(np.arange(1, 11, 2))

# 6. linspace
print("\nLinspace:")
print(np.linspace(0, 10, 5))

# 7. NumPy calculation
marks = np.array([70, 80, 90, 60, 85])

print("\nUpdated Marks:")
print(marks + 5)
