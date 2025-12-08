# ============================================================================
# NUMPY CHEAT SHEET - Programming and Systems Development Exam
# ============================================================================
# This cheat sheet covers all NumPy operations you'll need for your exam
# ============================================================================

import numpy as np
import pandas as pd

# ============================================================================
# 1. CREATING ARRAYS
# ============================================================================

# --- Create array from list ---
arr = np.array([1, 2, 3, 4, 5])
print(arr)

# --- Create 2D array (matrix) ---
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print(matrix)

# --- Create array of zeros ---
zeros = np.zeros(5)              # 1D array of 5 zeros
zeros_2d = np.zeros((3, 4))      # 3x4 matrix of zeros

# --- Create array of ones ---
ones = np.ones(5)                # 1D array of 5 ones
ones_2d = np.ones((2, 3))        # 2x3 matrix of ones

# --- Create array with range of values ---
arr = np.arange(10)              # [0, 1, 2, ..., 9]
arr = np.arange(5, 15)           # [5, 6, 7, ..., 14]
arr = np.arange(0, 10, 2)        # [0, 2, 4, 6, 8] (step of 2)

# --- Create array with evenly spaced values ---
arr = np.linspace(0, 10, 5)      # 5 values from 0 to 10
# Result: [0.0, 2.5, 5.0, 7.5, 10.0]

# --- Create identity matrix ---
identity = np.eye(3)             # 3x3 identity matrix

# --- Create array of random values ---
random_arr = np.random.random(5)          # 5 random values [0, 1)
random_2d = np.random.random((3, 4))      # 3x4 random matrix

# --- Create array of random integers ---
random_ints = np.random.randint(0, 10, 5)       # 5 random ints [0, 10)
random_ints = np.random.randint(0, 100, (3, 4)) # 3x4 random int matrix

# --- Create array with random normal distribution ---
normal = np.random.randn(5)              # Standard normal (mean=0, std=1)
normal_2d = np.random.randn(3, 4)        # 3x4 matrix
normal_custom = np.random.normal(50, 10, 100)  # mean=50, std=10, 100 values

# --- Create empty array (uninitialized) ---
empty = np.empty(5)
empty_2d = np.empty((3, 4))

# --- Create array filled with specific value ---
filled = np.full(5, 7)           # [7, 7, 7, 7, 7]
filled_2d = np.full((2, 3), 9)   # 2x3 matrix filled with 9


# ============================================================================
# 2. ARRAY PROPERTIES
# ============================================================================

arr = np.array([[1, 2, 3], [4, 5, 6]])

# --- Get shape of array ---
print(arr.shape)                 # (2, 3) - 2 rows, 3 columns

# --- Get number of dimensions ---
print(arr.ndim)                  # 2

# --- Get total number of elements ---
print(arr.size)                  # 6

# --- Get data type ---
print(arr.dtype)                 # int64 (or int32)

# --- Get item size in bytes ---
print(arr.itemsize)

# --- Get total size in bytes ---
print(arr.nbytes)


# ============================================================================
# 3. ARRAY INDEXING AND SLICING
# ============================================================================

arr = np.array([10, 20, 30, 40, 50])

# --- Access single element ---
print(arr[0])                    # 10
print(arr[-1])                   # 50 (last element)

# --- Slicing ---
print(arr[1:4])                  # [20, 30, 40]
print(arr[:3])                   # [10, 20, 30]
print(arr[2:])                   # [30, 40, 50]
print(arr[::2])                  # [10, 30, 50] (every 2nd element)

# --- 2D array indexing ---
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(matrix[0, 0])              # 1 (first row, first column)
print(matrix[1, 2])              # 6 (second row, third column)
print(matrix[0])                 # [1, 2, 3] (entire first row)
print(matrix[:, 0])              # [1, 4, 7] (entire first column)
print(matrix[0:2, 1:3])          # Submatrix: rows 0-1, columns 1-2

# --- Boolean indexing ---
arr = np.array([1, 2, 3, 4, 5])
mask = arr > 3
print(arr[mask])                 # [4, 5]
print(arr[arr > 3])              # [4, 5] (direct filtering)

# --- Fancy indexing ---
arr = np.array([10, 20, 30, 40, 50])
indices = [0, 2, 4]
print(arr[indices])              # [10, 30, 50]


# ============================================================================
# 4. ARRAY OPERATIONS
# ============================================================================

arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([5, 4, 3, 2, 1])

# --- Element-wise addition ---
result = arr1 + arr2             # [6, 6, 6, 6, 6]
result = np.add(arr1, arr2)

# --- Element-wise subtraction ---
result = arr1 - arr2
result = np.subtract(arr1, arr2)

# --- Element-wise multiplication ---
result = arr1 * arr2
result = np.multiply(arr1, arr2)

# --- Element-wise division ---
result = arr1 / arr2
result = np.divide(arr1, arr2)

# --- Element-wise power ---
result = arr1 ** 2               # [1, 4, 9, 16, 25]
result = np.power(arr1, 2)

# --- Square root ---
result = np.sqrt(arr1)

# --- Exponential ---
result = np.exp(arr1)

# --- Logarithm ---
result = np.log(arr1)            # Natural log
result = np.log10(arr1)          # Base 10 log

# --- Absolute value ---
arr = np.array([-1, -2, 3, -4])
result = np.abs(arr)             # [1, 2, 3, 4]

# --- Scalar operations ---
arr = np.array([1, 2, 3, 4, 5])
result = arr + 10                # [11, 12, 13, 14, 15]
result = arr * 2                 # [2, 4, 6, 8, 10]
result = arr / 2                 # [0.5, 1.0, 1.5, 2.0, 2.5]


# ============================================================================
# 5. STATISTICAL OPERATIONS
# ============================================================================

arr = np.array([10, 20, 30, 40, 50])

# --- Sum ---
total = np.sum(arr)              # 150
total = arr.sum()

# --- Mean (average) ---
average = np.mean(arr)           # 30.0
average = arr.mean()

# --- Median ---
median = np.median(arr)          # 30.0

# --- Standard deviation ---
std = np.std(arr)
std = arr.std()

# --- Variance ---
var = np.var(arr)
var = arr.var()

# --- Minimum ---
minimum = np.min(arr)            # 10
minimum = arr.min()

# --- Maximum ---
maximum = np.max(arr)            # 50
maximum = arr.max()

# --- Index of minimum ---
min_idx = np.argmin(arr)         # 0

# --- Index of maximum ---
max_idx = np.argmax(arr)         # 4

# --- Percentile ---
p25 = np.percentile(arr, 25)     # 25th percentile
p75 = np.percentile(arr, 75)     # 75th percentile

# --- Count non-zero elements ---
arr = np.array([0, 1, 0, 3, 4, 0])
count = np.count_nonzero(arr)    # 3

# --- 2D array statistics ---
matrix = np.array([[1, 2, 3], [4, 5, 6]])

# Statistics along axis
sum_rows = np.sum(matrix, axis=1)      # Sum each row: [6, 15]
sum_cols = np.sum(matrix, axis=0)      # Sum each column: [5, 7, 9]

mean_rows = np.mean(matrix, axis=1)    # Mean of each row
mean_cols = np.mean(matrix, axis=0)    # Mean of each column


# ============================================================================
# 6. RESHAPING ARRAYS
# ============================================================================

arr = np.array([1, 2, 3, 4, 5, 6])

# --- Reshape array ---
reshaped = arr.reshape(2, 3)     # Convert to 2x3 matrix
reshaped = arr.reshape(3, 2)     # Convert to 3x2 matrix
reshaped = arr.reshape(2, -1)    # Auto-calculate second dimension

# --- Flatten array (convert to 1D) ---
matrix = np.array([[1, 2, 3], [4, 5, 6]])
flat = matrix.flatten()          # [1, 2, 3, 4, 5, 6]
flat = matrix.ravel()            # Alternative method

# --- Transpose ---
matrix = np.array([[1, 2, 3], [4, 5, 6]])
transposed = matrix.T
transposed = np.transpose(matrix)

# --- Add new axis ---
arr = np.array([1, 2, 3])
arr_2d = arr[:, np.newaxis]      # Convert to column vector
arr_2d = arr[np.newaxis, :]      # Convert to row vector


# ============================================================================
# 7. COMBINING ARRAYS
# ============================================================================

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

# --- Concatenate (join) arrays ---
result = np.concatenate([arr1, arr2])    # [1, 2, 3, 4, 5, 6]

# --- Stack arrays vertically ---
result = np.vstack([arr1, arr2])         # [[1, 2, 3], [4, 5, 6]]
result = np.row_stack([arr1, arr2])

# --- Stack arrays horizontally ---
arr1 = np.array([[1], [2], [3]])
arr2 = np.array([[4], [5], [6]])
result = np.hstack([arr1, arr2])         # [[1, 4], [2, 5], [3, 6]]
result = np.column_stack([arr1, arr2])

# --- Append to array ---
arr = np.array([1, 2, 3])
result = np.append(arr, [4, 5])          # [1, 2, 3, 4, 5]

# --- Insert into array ---
arr = np.array([1, 2, 3, 4])
result = np.insert(arr, 2, 99)           # [1, 2, 99, 3, 4]


# ============================================================================
# 8. ARRAY MANIPULATION
# ============================================================================

arr = np.array([3, 1, 4, 1, 5, 9, 2, 6])

# --- Sort array ---
sorted_arr = np.sort(arr)        # [1, 1, 2, 3, 4, 5, 6, 9]
arr.sort()                       # Sort in-place

# --- Get sorted indices ---
indices = np.argsort(arr)

# --- Reverse array ---
reversed_arr = arr[::-1]
reversed_arr = np.flip(arr)

# --- Unique values ---
arr = np.array([1, 2, 2, 3, 3, 3, 4])
unique = np.unique(arr)          # [1, 2, 3, 4]

# --- Unique with counts ---
unique, counts = np.unique(arr, return_counts=True)

# --- Remove element ---
arr = np.array([1, 2, 3, 4, 5])
result = np.delete(arr, 2)       # Remove element at index 2


# ============================================================================
# 9. CONDITIONAL OPERATIONS
# ============================================================================

arr = np.array([1, 2, 3, 4, 5])

# --- Where (conditional selection) ---
result = np.where(arr > 3, arr, 0)       # Replace values ≤3 with 0
# Result: [0, 0, 0, 4, 5]

# --- Where (get indices) ---
indices = np.where(arr > 3)              # Indices where condition is True

# --- Clip values ---
result = np.clip(arr, 2, 4)              # Clip values to range [2, 4]
# Result: [2, 2, 3, 4, 4]

# --- Replace values ---
arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 0                         # Replace values > 3 with 0


# ============================================================================
# 10. COMPARISON OPERATIONS
# ============================================================================

arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([5, 4, 3, 2, 1])

# --- Element-wise comparison ---
result = arr1 > 3                # [False, False, False, True, True]
result = arr1 == arr2            # [False, False, True, False, False]
result = arr1 != arr2
result = arr1 >= arr2

# --- Logical operations ---
result = (arr1 > 2) & (arr1 < 5) # AND: [False, False, True, True, False]
result = (arr1 < 2) | (arr1 > 4) # OR: [True, False, False, False, True]
result = ~(arr1 > 3)             # NOT: [True, True, True, False, False]

# --- Any and all ---
arr = np.array([1, 2, 3, 4, 5])
any_greater = np.any(arr > 3)    # True (at least one > 3)
all_greater = np.all(arr > 3)    # False (not all > 3)


# ============================================================================
# 11. WORKING WITH PANDAS
# ============================================================================

# --- Convert Pandas Series to NumPy array ---
df = pd.DataFrame({'Height': [165, 172, 166, 180, 170]})
heights_array = df['Height'].values          # NumPy array
heights_array = df['Height'].to_numpy()      # Alternative

# --- Convert NumPy array to Pandas Series ---
arr = np.array([165, 172, 166, 180, 170])
series = pd.Series(arr)

# --- Convert NumPy array to Pandas DataFrame ---
arr = np.array([[1, 2, 3], [4, 5, 6]])
df = pd.DataFrame(arr, columns=['A', 'B', 'C'])

# --- Use NumPy functions on Pandas Series ---
df = pd.DataFrame({'Height': [165, 172, 166, 180, 170]})
mean_height = np.mean(df['Height'])
max_height = np.max(df['Height'])
std_height = np.std(df['Height'])


# ============================================================================
# 12. MATHEMATICAL OPERATIONS
# ============================================================================

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

# --- Dot product ---
dot = np.dot(arr1, arr2)         # 1*4 + 2*5 + 3*6 = 32

# --- Matrix multiplication ---
matrix1 = np.array([[1, 2], [3, 4]])
matrix2 = np.array([[5, 6], [7, 8]])
result = np.matmul(matrix1, matrix2)
result = matrix1 @ matrix2       # Alternative syntax

# --- Cross product ---
cross = np.cross(arr1, arr2)

# --- Round values ---
arr = np.array([1.234, 2.567, 3.891])
rounded = np.round(arr, 2)       # [1.23, 2.57, 3.89]
rounded = np.round(arr)          # [1., 3., 4.]

# --- Floor and ceiling ---
arr = np.array([1.2, 2.7, 3.9])
floor = np.floor(arr)            # [1., 2., 3.]
ceil = np.ceil(arr)              # [2., 3., 4.]

# --- Trigonometric functions ---
angles = np.array([0, np.pi/2, np.pi])
sines = np.sin(angles)
cosines = np.cos(angles)
tangents = np.tan(angles)


# ============================================================================
# 13. RANDOM NUMBER GENERATION (Important for ML/Data Generation)
# ============================================================================

# --- Set random seed (for reproducibility) ---
np.random.seed(42)

# --- Random floats [0, 1) ---
random_arr = np.random.random(10)
random_arr = np.random.rand(10)          # Alternative

# --- Random integers ---
random_ints = np.random.randint(0, 100, 10)   # 10 random ints [0, 100)

# --- Random normal distribution (mean=0, std=1) ---
normal = np.random.randn(100)

# --- Random normal with custom mean and std ---
custom_normal = np.random.normal(loc=50, scale=10, size=100)
# Mean=50, Standard deviation=10, 100 samples

# --- Random choice from array ---
arr = np.array([1, 2, 3, 4, 5])
choice = np.random.choice(arr)           # Random element
choices = np.random.choice(arr, size=3)  # 3 random elements

# --- Shuffle array ---
arr = np.array([1, 2, 3, 4, 5])
np.random.shuffle(arr)                   # Shuffles in-place

# --- Random permutation ---
arr = np.array([1, 2, 3, 4, 5])
shuffled = np.random.permutation(arr)    # Returns shuffled copy


# ============================================================================
# 14. SAVING AND LOADING
# ============================================================================

arr = np.array([1, 2, 3, 4, 5])

# --- Save array to file ---
np.save('array.npy', arr)

# --- Load array from file ---
loaded = np.load('array.npy')

# --- Save multiple arrays ---
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
np.savez('arrays.npz', a=arr1, b=arr2)

# --- Load multiple arrays ---
data = np.load('arrays.npz')
arr1 = data['a']
arr2 = data['b']

# --- Save to text file ---
np.savetxt('array.txt', arr)

# --- Load from text file ---
loaded = np.loadtxt('array.txt')


# ============================================================================
# 15. COMMON EXAM PATTERNS
# ============================================================================

# --- PATTERN 1: Generate synthetic data for testing ---
# Generate 100 samples with 10 features each
data = np.random.randn(100, 10)
targets = np.random.randn(100, 1)

# --- PATTERN 2: Calculate statistics on DataFrame column ---
df = pd.DataFrame({'Height': [165, 172, 166, 180, 170, 182]})
heights = df['Height'].values
mean = np.mean(heights)
min_val = np.min(heights)
max_val = np.max(heights)
std = np.std(heights)

# --- PATTERN 3: Data normalization ---
arr = np.array([10, 20, 30, 40, 50])
# Min-max normalization to [0, 1]
normalized = (arr - np.min(arr)) / (np.max(arr) - np.min(arr))
# Standardization (mean=0, std=1)
standardized = (arr - np.mean(arr)) / np.std(arr)

# --- PATTERN 4: Filter and process data ---
heights = np.array([165, 172, 166, 180, 170, 182])
tall_heights = heights[heights > 175]    # [180, 182]
count_tall = np.sum(heights > 175)       # 2

# --- PATTERN 5: Create bins/categories ---
heights = np.array([165, 172, 166, 180, 170, 182])
bins = [0, 170, 180, 200]
categories = np.digitize(heights, bins)
# Returns bin indices for each value

# --- PATTERN 6: Calculate percentage ---
total = np.sum(arr)
percentages = (arr / total) * 100


# ============================================================================
# 16. QUICK REFERENCE - MOST COMMON OPERATIONS FOR YOUR EXAM
# ============================================================================

"""
CREATING ARRAYS:
    arr = np.array([1, 2, 3, 4, 5])
    zeros = np.zeros(10)
    ones = np.ones(10)
    random = np.random.randn(100)  # Normal distribution

STATISTICS:
    mean = np.mean(arr)
    median = np.median(arr)
    std = np.std(arr)
    min_val = np.min(arr)
    max_val = np.max(arr)
    sum_val = np.sum(arr)

OPERATIONS:
    arr + 10                       # Add 10 to all elements
    arr * 2                        # Multiply all by 2
    arr ** 2                       # Square all elements
    np.sqrt(arr)                   # Square root
    
FILTERING:
    filtered = arr[arr > 10]       # Elements > 10
    indices = np.where(arr > 10)   # Indices where > 10

SORTING:
    sorted_arr = np.sort(arr)
    arr.sort()                     # In-place sort

PANDAS INTEGRATION:
    arr = df['Column'].values      # Convert Series to NumPy
    df = pd.DataFrame(arr)         # Convert NumPy to DataFrame

RESHAPING:
    reshaped = arr.reshape(5, 2)   # Reshape to 5x2
    flat = matrix.flatten()        # Flatten to 1D

RANDOM DATA:
    np.random.seed(42)             # Set seed
    data = np.random.randn(100, 10)  # 100 samples, 10 features
    ints = np.random.randint(0, 100, 50)  # 50 random ints
"""

print("NumPy Cheat Sheet Complete!")
