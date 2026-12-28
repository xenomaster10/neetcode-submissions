from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        queue = deque([])
        time = 0
        for sr in range(row):
            for sc in range(col):
                if grid[sr][sc] == 2:
                    queue.append((sr,sc))
        while queue:
            size = len(queue)
            while size > 0:
                ur, uc = queue.popleft()
                size -= 1
                for dr, dc in [(0,1), (-1,0), (1,0), (0,-1)]:
                    nr, nc = ur + dr, uc + dc
                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 1:
                        queue.append((nr,nc))
                        grid[nr][nc] = 2
            if queue:
                time += 1

        for sr in range(row):
                for sc in range(col):
                    if grid[sr][sc] == 1:
                        return -1
        return time
