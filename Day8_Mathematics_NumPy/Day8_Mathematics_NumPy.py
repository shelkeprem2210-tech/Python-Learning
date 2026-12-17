
import numpy as np

# 1. Mean, Median and Standard Deviation

marks = np.array([60, 70, 80, 90, 100])

print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Standard Deviation:", np.std(marks))


# 2. Sum, Minimum and Maximum

print("\nSum:", np.sum(marks))
print("Minimum:", np.min(marks))
print("Maximum:", np.max(marks))


# 3. Axis Concept

a = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\nSum along axis 0:", np.sum(a, axis=0))
print("Sum along axis 1:", np.sum(a, axis=1))

print("Mean along axis 0:", np.mean(a, axis=0))
print("Mean along axis 1:", np.mean(a, axis=1))


# 4. Dot Product

x = np.array([2, 3, 4])
y = np.array([5, 6, 7])

print("\nDot Product:", np.dot(x, y))


# 5. Matrix Multiplication

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

print("\nMatrix Multiplication:")
print(A @ B)


# 6. Transpose

print("\nTranspose:")
print(A.T)


# 7. Determinant

print("\nDeterminant:")
print(np.linalg.det(A))


# 8. Inverse

print("\nInverse:")
print(np.linalg.inv(A))
