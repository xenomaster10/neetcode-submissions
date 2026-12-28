from collections import defaultdict, deque
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = defaultdict(list)
        for v1, v2 in edges:
            graph[v1].append(v2)
            graph[v2].append(v1)
        
        queue = deque()
        visited = set()
        sol = 0
        for i in range(n):
            if i not in visited:
                queue.append(i)
                sol += 1
            while queue:
                u = queue.popleft()
                for child in graph[u]:
                    if child not in visited:
                        visited.add(child)
                        queue.append(child)
        return sol

                    





        