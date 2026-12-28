class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        dist = [float("inf")]*len(points)
        dist[0] = 0
        sol = 0
        for _ in range(n):
            best = float("inf")
            u = -1
            for i in range(n):
                if dist[i] < best and dist[i] != float("inf"):
                    u = i
                    best = dist[i]
            dist[u] = -1
            sol += best
            for i in range(n):
                if dist[i] == -1:
                    continue
                dist[i] = min(dist[i],abs(points[u][0]-points[i][0]) + abs(points[u][1]-points[i][1]))
        return sol
            