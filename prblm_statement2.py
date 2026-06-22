import time
import random
import matplotlib.pyplot as plt

# -------------------------------
# Interpolation Search
# -------------------------------
def interpolation_search(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high and arr[low] <= target <= arr[high]:

        comparisons += 1

        if arr[low] == arr[high]:
            if arr[low] == target:
                return low, comparisons
            return -1, comparisons

        pos = low + int(
            ((target - arr[low]) * (high - low))
            / (arr[high] - arr[low])
        )

        if arr[pos] == target:
            return pos, comparisons

        elif arr[pos] < target:
            low = pos + 1

        else:
            high = pos - 1

    return -1, comparisons


# -------------------------------
# Binary Search
# -------------------------------
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high:

        comparisons += 1

        mid = (low + high) // 2

        if arr[mid] == target:
            return mid, comparisons

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1, comparisons


# -------------------------------
# Performance Analysis
# -------------------------------
sizes = [1000, 5000, 10000, 50000, 100000]

interp_times = []
binary_times = []

print("\nPERFORMANCE COMPARISON OF INTERPOLATION SEARCH AND BINARY SEARCH\n")

print(f"{'Size':<10}{'IS Time(ms)':<15}{'BS Time(ms)':<15}"
      f"{'IS Comparisons':<18}{'BS Comparisons':<18}")

print("-" * 75)

for size in sizes:

    # Uniformly distributed sorted array
    arr = list(range(1, size * 2, 2))

    # Random key from array
    target = arr[random.randint(0, len(arr) - 1)]

    # Interpolation Search
    start = time.perf_counter()

    for _ in range(100):
        idx1, comp1 = interpolation_search(arr, target)

    is_time = ((time.perf_counter() - start) / 100) * 1000

    # Binary Search
    start = time.perf_counter()

    for _ in range(100):
        idx2, comp2 = binary_search(arr, target)

    bs_time = ((time.perf_counter() - start) / 100) * 1000

    interp_times.append(is_time)
    binary_times.append(bs_time)

    print(f"{size:<10}{is_time:<15.6f}{bs_time:<15.6f}"
          f"{comp1:<18}{comp2:<18}")

# -------------------------------
# Complexity Information
# -------------------------------
print("\nTIME AND SPACE COMPLEXITY\n")

print("Interpolation Search")
print("Best Case    : O(1)")
print("Average Case : O(log log n)")
print("Worst Case   : O(n)")
print("Space        : O(1)\n")

print("Binary Search")
print("Best Case    : O(1)")
print("Average Case : O(log n)")
print("Worst Case   : O(log n)")
print("Space        : O(1)\n")

# -------------------------------
# Graph
# -------------------------------
plt.figure(figsize=(8, 5))

plt.plot(sizes, interp_times, marker='o', label='Interpolation Search')
plt.plot(sizes, binary_times, marker='s', label='Binary Search')

plt.xlabel("Array Size")
plt.ylabel("Execution Time (ms)")
plt.title("Interpolation Search vs Binary Search")
plt.legend()
plt.grid(True)

plt.show()