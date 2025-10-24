import pandas as pd
from CreateClusters import *
from MaxSubarray import find_max_subarrays
from ClosestPair import find_closest_pair
from Visuals.MaxSubarrayVisual import max_subarray_visual
from Visuals.ClusterVisual import cluster_visual
from Visuals.ClostestPairVisual import closest_pair_visual

# Read in csv file as DataFrame
csv_path = "/Users/andrewherman/CMP463/Project 1/ABP_DB.csv"
df = pd.read_csv(csv_path)  # Read in pulse data

all_clusters = []
all_maximum_subarrays = []
for i, row in df.iterrows():
    # Filter just time series from data
    time_series = row.loc['1':'1250'].to_numpy()

    # Kadanes Algorithm to find max consecutuve subarrays in each time series
    all_maximum_subarrays.append(find_max_subarrays(time_series))

    # Put read row in a tuple and append into all segment array to pass into CreateClusters
    all_clusters.append((row["SubjectId"], row["Segment"], time_series))

"""Display Sorting for Max Subarrays"""
all_maximum_subarrays.sort(key=lambda x: x[0])

for i in range(5):  # len(all_maximum_subarrays)
    max_sum = all_maximum_subarrays[i][0]
    interval = all_maximum_subarrays[i][1]
    subarray = all_maximum_subarrays[i][2]
    print(f"Time Series {i} | Sum {max_sum} | Interval {interval} | Subarray {subarray[:5]}")

"""Build Clusters"""
max_cluster = int(len(all_clusters) * 0.3)  # Max clusters will be set to 30% of total segments
max_cluster_size = 400
cluster_builder = CreateClusters(all_clusters)
clusters = cluster_builder.build_clusters()

print("*" * 100)
print(f"Total Clusters Created: {len(clusters)}")
print("*" * 100)
all_closest_pairs = []
for i in range(len(clusters)):
    closest_series, closest_dist = find_closest_pair(clusters[i])
    all_closest_pairs.append([closest_series, closest_dist])
    subj1, seg1, sub2, seg2 = all_closest_pairs[i][0][0][0], all_closest_pairs[i][0][1][0], all_closest_pairs[i][0][1][
        0], all_closest_pairs[i][0][1][1]
    cp_dist = all_closest_pairs[0][1]
    print(
        f"Closest Pair in Cluster {i + 1}:\n\tSubject {subj1}, Segment {seg1}\n\tSubject {sub2}, Segment {seg2}\n\tDistance: {cp_dist}")

# Visualize Clusters by how many segments are in each cluster
cluster_visual(clusters)
closest_pair_visual = closest_pair_visual(all_closest_pairs)
max_subarray_visual(all_maximum_subarrays)
