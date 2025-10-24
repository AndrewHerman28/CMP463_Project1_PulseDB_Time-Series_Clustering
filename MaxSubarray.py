import numpy as np


def Kadanes(arr):
    max_sum = current_sum = arr[0]
    start = end = s = 0

    for i in range(1, len(arr)):
        # Current sum is negative, reset
        if current_sum + arr[i] < arr[i]:
            current_sum = arr[i]
            s = i
        else:
            # Add to current sum
            current_sum += arr[i]

        # Update max sum
        if current_sum > max_sum:
            max_sum = current_sum
            start = s  # Beginning of subarray
            end = i

    return start, end


def find_max_subarrays(series):
    differences = []

    # Gather consecutive differences
    for i in range(1, len(series)):
        differences.append(series[i] - series[i - 1])

    # Kadanes Algorithm
    start, end = Kadanes(differences)

    # Map to original series
    subarray = series[start:end + 2]
    sub_sum = np.sum(subarray)
    return sub_sum, (start, end + 1), subarray
