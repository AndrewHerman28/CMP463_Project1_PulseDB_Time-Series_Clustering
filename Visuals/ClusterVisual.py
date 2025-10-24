import matplotlib.pyplot as plt
import numpy as np


def cluster_visual(clusters):
    BAR_COLOR = "steelblue"
    EDGE_COLOR = "black"
    ALPHA_SHADE = 0.8

    cluster_lengths = [len(cluster) for cluster in clusters] #Size of each cluster
    x = np.arange(len(cluster_lengths)) #Cluster id

    plt.figure(figsize=(10, 6))
    bars = plt.bar([i for i in range(len(clusters))], cluster_lengths, color=BAR_COLOR, edgecolor=EDGE_COLOR,
                   alpha=ALPHA_SHADE)

    plt.xlabel('Cluster', fontsize=12, labelpad=10)
    plt.ylabel('Segments Count', fontsize=12, labelpad=10)
    plt.title('Segment Count in Each Cluster', fontsize=14, pad=15)
    plt.xticks(x, [f"C{i+1}" for i in x], rotation=45)
    plt.grid(axis="y", linestyle="--", alpha=ALPHA_SHADE)

    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() // 2, height + 0.5, f"{int(height)}", ha="center", va="bottom",
                 fontsize=10)

    plt.tight_layout()
    plt.show()
