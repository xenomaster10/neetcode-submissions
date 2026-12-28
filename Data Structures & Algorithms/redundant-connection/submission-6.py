from collections import defaultdict, deque

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        degree = [0]*len(edges)
        for v1, v2 in edges:
            degree[v1-1] += 1
            degree[v2-1] += 1
            graph[v1].append(v2)
            graph[v2].append(v1)

        queue = deque([i + 1 for i, deg in enumerate(degree) if deg == 1])
        while queue:
            u = queue.popleft()
            for child in graph[u]:
                degree[u-1] -= 1
                degree[child-1] -= 1
                if degree[child-1] == 1:
                    queue.append(child)

        for v1, v2 in reversed(edges):
            if degree[v1-1] > 0 and degree[v2-1] > 0:
                return [v1,v2]
