from collections import defaultdict, deque

class Solution:
    def findRedundantConnection(self, edges):
        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        degree = {u: len(nbrs) for u, nbrs in graph.items()}
        queue = deque(u for u in degree if degree[u] == 1)

        while queue:
            u = queue.popleft()
            degree[u] = 0
            for v in graph[u]:
                degree[v] -= 1
                if degree[v] == 1:
                    queue.append(v)

        for a, b in reversed(edges):
            if degree[a] and degree[b]:
                return [a, b]
