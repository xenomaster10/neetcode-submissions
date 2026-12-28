from collections import deque
INF = 2147483647

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row, col = len(grid), len(grid[0])
        queue = deque([])
        for sr in range(row):
            for sc in range(col):
                if not grid[sr][sc]:
                    queue.append((sr,sc,0))
        while queue:
            ur, uc, dist = queue.popleft()
            for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                nr, nc = ur + dr, uc + dc
                if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == INF:
                    queue.append((nr,nc, dist + 1))
                    grid[nr][nc] = dist + 1



