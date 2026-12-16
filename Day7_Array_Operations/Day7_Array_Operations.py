
import numpy as np

# 1. Indexing
a = np.array([10, 20, 30, 40, 50])

print("First element:", a[0])
print("Last element:", a[-1])

# 2. Slicing
print("\nSlicing:")
print(a[1:4])
print(a[::2])

# 3. 2D indexing and slicing
b = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\n2D Indexing:")
print(b[1, 2])

print("\nFirst two rows:")
print(b[0:2, :])

print("\nSecond column:")
print(b[:, 1])

# 4. Reshape
c = np.arange(1, 7)

print("\nReshape:")
print(c.reshape(2, 3))

# 5. Flatten
print("\nFlatten:")
print(b.flatten())

# 6. Mathematical operations
x = np.array([10, 20, 30])
y = np.array([1, 2, 3])

print("\nAddition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Power:", x ** 2)

# 7. Mathematical functions
marks = np.array([70, 80, 90, 60, 85])

print("\nTotal:", np.sum(marks))
print("Average:", np.mean(marks))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))

# 8. Broadcasting
p = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

q = np.array([1, 2, 3])

print("\nBroadcasting:")
print(p + q)
