from collections import deque, defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        graph = defaultdict(list)
        for v1, v2 in edges:
            graph[v1].append(v2)
            graph[v2].append(v1)
        visited = {0}
        queue = deque([0])
        while queue:
            u = queue.popleft()
            for child in graph[u]:
                if child not in visited:
                    visited.add(child)
                    queue.append(child)

        return len(visited) == n

