from collections import deque
class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        row, col = len(grid), len(grid[0])
        sol = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] == "1":
                    sol += 1
                    grid[r][c] = "0"
                    queue = deque([(r,c)])
                    while queue:
                        u = queue.popleft()
                        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == "1":
                                grid[nr][nc] = "0"
                                queue.append((nr,nc))

        return sol