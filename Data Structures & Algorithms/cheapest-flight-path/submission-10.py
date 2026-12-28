import heapq
from collections import defaultdict
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        dist = [[float("inf")] * (k + 2) for _ in range(n)]
        for dep, arr, cost in flights:
            graph[dep].append((arr, cost))
        min_heap = [(0, 0, src)]
        while min_heap:
            cost, stops, src = heapq.heappop(min_heap)
            if src == dst:
                return cost
            for child in graph[src]:
                if stops <= k and cost + child[1] < dist[child[0]][stops + 1]:
                    heapq.heappush(min_heap,(cost + child[1], stops + 1, child[0]))
                    dist[child[0]][stops + 1] = cost + child[1]
        return -1



        