import numpy as np

class CreateClusters:
    def __init__(self, segments, max_clusters=3, min_cluster_size=2):
        self.segments = segments
        self.max_cluster_size = 75
        self.min_cluster_size = 15
        self.total_clusters = int(len(segments) * 0.2)  # 20% of total segments  int(len(segments) * 0.2)

        # Calculate global SSE threshold
        time_series = [seg[2] for seg in segments]
        mean_ts = np.mean(time_series, axis=0)
        total_SSE = sum(np.sum((series - mean_ts) ** 2) for series in time_series)
        self.sse_threshold = total_SSE * 0.2  # 1% will make more clusters that are tighter and smaller

    def build_clusters(self):
        clusters = self.divide_clusters(self.segments, [])
        clusters = self.balance_clusters(clusters)
        return clusters

    #Balance clusters to have more equal lengths
    def balance_clusters(self, clusters):
        new_cluster = []

        for cluster in clusters:
            # Current cluster is too large, so divide it into smaller clusters
            if len(cluster) > self.max_cluster_size * 2:
                sub_clusters = self.divide_clusters(cluster, [])
                new_cluster.extend(sub_clusters)
            else:
                new_cluster.append(cluster)

        return new_cluster

    def divide_clusters(self, cluster, all_clusters):
        # If cluster is too small, return it as is
        if len(cluster) <= self.min_cluster_size:
            all_clusters.append(cluster)
            return all_clusters

        # Find the two furthest time series values of current cluster
        furthest_pair = self.find_furthest_pair(cluster)
        if furthest_pair is None:
            all_clusters.append(cluster)
            return all_clusters

        # Divide segments into 2 clusters with an overflow
        min_index, max_index = furthest_pair
        cluster_1, cluster_2 = self.split_clusters(cluster, min_index, max_index)

        # Get SSE for each sub cluster
        sse_1 = self.get_sse([s1[2] for s1 in cluster_1])
        sse_2 = self.get_sse([s2[2] for s2 in cluster_2])

        # Continue if number of clusters is less than total clusters

        if len(all_clusters) < self.total_clusters and self.min_cluster_size <= len(
                cluster_1) and sse_1 > self.sse_threshold:
            all_clusters = self.divide_clusters(cluster_1, all_clusters)
        else:
            all_clusters.append(cluster_1)

        if len(all_clusters) < self.total_clusters and self.min_cluster_size <= len(
                cluster_2) and sse_2 > self.sse_threshold:
            all_clusters = self.divide_clusters(cluster_2, all_clusters)
        else:
            all_clusters.append(cluster_2)

        return all_clusters

    def find_furthest_pair(self, cluster):
        n = len(cluster)
        if n <= 2: #1 segment in cluster
            return None

        # Pick random 20% of total segments to find furthest pair
        sample_size = max(2, int(n * 0.2))
        sample_pointers = np.random.choice(n, sample_size, replace=False)
        sample = [cluster[i] for i in sample_pointers]

        furthest_dist = float('-inf')
        furthest_pair = None
        for i in range(sample_size):
            for j in range(i + 1, sample_size):
                d = np.linalg.norm(sample[i][2] - sample[j][2])
                if d > furthest_dist:
                    #Update furthest pair and distance
                    furthest_dist = d
                    furthest_pair = (sample_pointers[i], sample_pointers[j])
        return furthest_pair

    def split_clusters(self, cluster, min_, max_):
        cluster_1, cluster_2 = [], []
        min_index, max_index = cluster[min_][2], cluster[max_][2]

        for subj, seg_id, series in cluster:
            #Closer to either min or max segment
            dist_1 = np.linalg.norm(series - min_index)
            dist_2 = np.linalg.norm(series - max_index)

            #Divide by distance to min and max segment
            if dist_1 <= dist_2:
                cluster_1.append((subj, seg_id, series))
            else:
                cluster_2.append((subj, seg_id, series))

        return cluster_1, cluster_2

    def get_sse(self, clusters):
        if len(clusters) == 0:
            return 0
        #Stack to array
        arr = np.stack(clusters)
        mean = np.mean(arr, axis=0) #Mean value of segments in cluster
        sse = float(np.sum((arr - mean) ** 2)) #Sum of Squared Error
        return sse
