import matplotlib.pyplot as plt
import numpy as np


def max_subarray_visual(all_maximum_subarrays):
    heat = np.zeros(1250)

    #Increase frequency of peak for each time series
    for i, (_, (start, end), __) in enumerate(all_maximum_subarrays):
        heat[start:end + 1] += 1

    plt.plot(heat)
    plt.title("Maximun Subarray Frequency Heatmap")
    plt.xlabel("Time Series")
    plt.ylabel("Frequency")
    plt.show()
