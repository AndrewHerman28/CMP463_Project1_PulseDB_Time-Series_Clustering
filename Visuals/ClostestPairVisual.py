import numpy as np
from matplotlib import pyplot as plt


def closest_pair_visual(closest_pair_data):
    BAR_COLOR = "steelblue"
    EDGE_COLOR = "black"
    ALPHA_SHADE = 0.8

    all_data = extract_closest_pair_data(closest_pair_data)
    n = len(all_data)

    x = [i for i in range(n)] #Cluster id
    y = [all_data[i]["distance"] for i in range(n)] #Distance of the closest pair
    plt.figure(figsize=(10, 6))
    bars = plt.bar(x, y, color=BAR_COLOR, edgecolor=EDGE_COLOR,
                   alpha=ALPHA_SHADE)

    plt.xlabel('Closest Pair from Cluster', fontsize=12, labelpad=10)
    plt.ylabel('Distance', fontsize=12, labelpad=10)
    plt.title('Closest Distance of Each Pair', fontsize=14, pad=15)
    plt.xticks(x, [f"Pair {i + 1}" for i in x], rotation=45)
    plt.grid(axis="y", linestyle="--", alpha=ALPHA_SHADE)

    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() // 2, height + 0.5, f"{int(height)}", ha="center", va="bottom",
                 fontsize=10)

    plt.tight_layout()
    plt.show()


#Helper function to extract data from closest pair data
def extract_closest_pair_data(closest_pair_data):
    all_data = []
    for i, data in enumerate(closest_pair_data):
        pairs = data[0]  # specific data of all data
        pair1, pair2 = pairs[0], pairs[1]  # Split the two segments

        data_values = {"subj_id_1": int(pair1[0]), "seg_id_1": int(pair1[1]), "subj_id_2": int(pair2[0]),
                       "seg_id_2": int(pair2[1]), "distance": round(data[1], 2)}
        all_data.append(data_values)
    return all_data
