import numpy as np
import time

print("=" * 60)
print("Task 1: Create an Array and Basic Math")
print("=" * 60)

# Create NumPy array with temperatures in Celsius
temps_celsius = np.array([22, 25, 28, 24, 26])

# Convert to Fahrenheit using vectorized operation
temps_fahrenheit = temps_celsius * 1.8 + 32

# Print both arrays
print(f"Celsius: {temps_celsius}")
print(f"Fahrenheit: {temps_fahrenheit}")

# Calculate average temperature in Fahrenheit
average_fahrenheit = round(np.mean(temps_fahrenheit), 1)
print(f"Average Fahrenheit: {average_fahrenheit}")

print("\n" + "=" * 60)
print("Task 2: Array Shape and Statistics")
print("=" * 60)

# Create array with test scores
test_scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

# Print shape
print(f"Shape: {test_scores.shape}")

# Total number of elements
total_elements = test_scores.size
print(f"Total elements: {total_elements}")

# Find highest and lowest scores
highest_score = np.max(test_scores)
lowest_score = np.min(test_scores)
print(f"Highest score: {highest_score}")
print(f"Lowest score: {lowest_score}")

# Calculate range
score_range = highest_score - lowest_score
print(f"Range: {score_range}")

print("\n" + "=" * 60)
print("Task 3: Performance Comparison")
print("=" * 60)

# Create NumPy array with numbers from 1 to 50000
numpy_array = np.arange(1, 50001)

# Create Python list with same numbers
python_list = list(range(1, 50001))

# Measure NumPy sum time
start_time_numpy = time.perf_counter()
numpy_sum = np.sum(numpy_array)
end_time_numpy = time.perf_counter()
numpy_time = end_time_numpy - start_time_numpy

# Measure Python sum time
start_time_python = time.perf_counter()
python_sum = sum(python_list)
end_time_python = time.perf_counter()
python_time = end_time_python - start_time_python

# Calculate speed difference
if numpy_time > 0:
    speed_factor = round(python_time / numpy_time, 1)
else:
    speed_factor = "N/A"

# Print results
print(f"NumPy sum: {numpy_sum}")
print(f"Python sum: {python_sum}")
print(f"NumPy time: {numpy_time:.4f} seconds")
print(f"Python time: {python_time:.4f} seconds")
print(f"NumPy is {speed_factor}x faster")

print("\n" + "=" * 60)
print("All tasks completed successfully!")
print("=" * 60)
