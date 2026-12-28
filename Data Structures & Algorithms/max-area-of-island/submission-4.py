from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        
        row, col = len(grid), len(grid[0])
        sol = 0
        for r in range(row):
            for c in range(col):
                if not grid[r][c]:
                    continue
                currSol = 1
                queue = deque([(r,c)])
                grid[r][c] = 0
                while queue:
                    ur, uc = queue.popleft()
                    for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
                        nr, nc = ur + dr, uc + dc
                        if 0 <= nr < r and 0 <= nc < c and grid[nr][nc]:
                            print(nr)
                            queue.append((nc,nr))
                            currSol += 1
                            grid[nr][nc] = 0
                sol = max(sol, currSol)
        return sol