from collections import deque
INF = 2147483647

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return
        row, col = len(grid), len(grid[0])
        queue = deque([])
        for sr in range(row):
            for sc in range(col):
                if not grid[sr][sc]:
                    queue.append((sr,sc,0))
        while queue:
            ur, uc, dist = queue.popleft()
            for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                nr, nc = sr + dr, sc + dc
                if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] is INF:
                    queue.append((nr,nc, dist + 1))
                    grid[nr][nc] = dist + 1
        return grid




