import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        min_heap = [(grid[0][0], 0, 0)]
        visited = set([(0,0)])
        n = len(grid)
        while min_heap:
            max_so_far, r, c = heapq.heappop(min_heap)
            if r == c == n - 1:
                return max_so_far
            for dr, dc in [(1, 0), (-1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
                    heapq.heappush(min_heap, (max(max_so_far, grid[nr][nc]), nr, nc))
                    visited.add((nr, nc))



