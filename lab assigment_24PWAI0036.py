# AI Mini Project using NumPy

import numpy as np

# Student marks dataset
students = np.array([
    [80, 75, 78, 85, 1],
    [40, 45, 50, 42, 0],
    [90, 88, 92, 95, 1],
    [65, 60, 70, 68, 1],
    [30, 35, 28, 40, 0],
    [85, 89, 84, 90, 1],
    [55, 50, 58, 54, 0],
    [72, 74, 70, 76, 1],
    [48, 46, 44, 49, 0],
    [79, 82, 80, 86, 1]
])

# Separating input and output
X = students[:, :-1]
y = students[:, -1]

print("Student Marks:\n")
print(X)

print("\nResults:")
print(y)

# Finding statistics
avg = np.mean(X)
highest = np.max(X)
lowest = np.min(X)

print("\nAverage Marks =", avg)
print("Highest Marks =", highest)
print("Lowest Marks =", lowest)

# Pass and fail count
pass_count = np.count_nonzero(y == 1)
fail_count = np.count_nonzero(y == 0)

print("\nNumber of Passed Students =", pass_count)
print("Number of Failed Students =", fail_count)

# Marks above 80
print("\nMarks greater than 80:")
print(X[X > 80])

# Marks below 50
print("\nMarks less than 50:")
print(X[X < 50])

# Data normalization
norm_data = (X - X.min()) / (X.max() - X.min())

print("\nNormalized Dataset:\n")
print(norm_data)

# Prediction logic
# Student passes if average marks are 60 or more

student_avg = np.mean(X, axis=1)

predicted_result = []

for i in student_avg:
    if i >= 60:
        predicted_result.append(1)
    else:
        predicted_result.append(0)

predicted_result = np.array(predicted_result)

print("\nPredicted Results:")
print(predicted_result)

# Accuracy checking
accuracy = (np.sum(predicted_result == y) / len(y)) * 100

print("\nPrediction Accuracy =", accuracy, "%")