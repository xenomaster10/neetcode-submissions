from collections import defaultdict
import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        dist = {i: float("inf") for i in range(1, n + 1)}
        dist[k] = 0
        for v1, v2, t in times:
            graph[v1].append((v2,t))
        minHeap = [(0, k)]
        while minHeap:
            d, v = heapq.heappop(minHeap)
            if d > dist[v]:
                continue
            for v, w in graph[v]:
                if d + w < dist[v]:
                    heapq.heappush(minHeap, (d + w, v))
                    dist[v] == d + w

        return -1 if any(d == float("inf") for d in dist.values()) else max(dist.values())
