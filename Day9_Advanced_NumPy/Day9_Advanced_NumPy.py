
import numpy as np

# 1. Boolean Masking

marks = np.array([45, 80, 35, 90, 60, 25, 75])

print("Marks greater than 50:")
print(marks[marks > 50])

print("Marks less than 50:")
print(marks[marks < 50])

print("Marks between 40 and 80:")
print(marks[(marks > 40) & (marks < 80)])


# 2. Fancy Indexing

a = np.array([10, 20, 30, 40, 50])

print("\nFancy Indexing:")
print(a[[0, 2, 4]])

b = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(b[[0, 1, 2], [1, 2, 0]])


# 3. Random Numbers

print("\nRandom Decimal:")
print(np.random.rand())

print("Random Integers:")
print(np.random.randint(1, 101, size=5))

print("Random 2D Array:")
print(np.random.randint(1, 10, size=(3, 3)))

np.random.seed(42)
print("Reproducible Random Numbers:")
print(np.random.randint(1, 100, size=5))


# 4. np.where()

print("\nPass or Fail:")
result = np.where(marks >= 50, "Pass", "Fail")
print(result)

print("Replace marks below 50 with zero:")
new_marks = np.where(marks < 50, 0, marks)
print(new_marks)


# 5. Sorting

numbers = np.array([50, 20, 80, 10, 40, 30])

print("\nAscending Order:")
print(np.sort(numbers))

print("Descending Order:")
print(np.sort(numbers)[::-1])


# 6. Unique Values

values = np.array([10, 20, 10, 30, 20, 10, 40])

print("\nUnique Values:")
print(np.unique(values))

unique_values, counts = np.unique(
    values, return_counts=True
)

print("Values:", unique_values)
print("Counts:", counts)
