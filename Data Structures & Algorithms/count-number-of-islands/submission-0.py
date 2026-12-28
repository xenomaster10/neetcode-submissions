class Solution:
	def numIslands(self, grid: List[List[str]]) -> int:
		row, col = len(grid), len(grid[0])
		def dfs(r, c):
			for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
				nr, nc = r + dr, c + dc
				if 0<= nr < row and 0<= nc < col and grid[nr][nc] == "1":
					grid[nr][nc] = "0"
					dfs(nr, nc)
		sol = 0
		for r in range(row):
			for c in range(col):
				if grid[r][c] == "1":
					sol += 1
					dfs(r,c)
		return sol
						  