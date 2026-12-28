class Solution:        
    
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        n, m = len(matrix), len(matrix[0])
        direction = 0
        pos = (0,0)
        move = [(0,1),(1,0),(0,-1),(-1,0)]
        sol = []
        for _ in range(n):
            for _ in range(m):
                r,  c = pos
                sol.append(matrix[r][c])
                matrix[r][c] = "v"
                rr, rc = move[direction]
                next_pos = (r + rr, c + rc)
                if next_pos[1] < 0 or next_pos[1] >= m or next_pos[0] >= n or matrix[next_pos[0]][next_pos[1]] == "v":
                    direction = (direction + 1) % 4
                    r,  c = pos
                    rr, rc = move[direction]
                    next_pos = (r + rr, c + rc)
                pos = next_pos
        return sol