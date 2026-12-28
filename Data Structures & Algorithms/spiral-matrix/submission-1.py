class Solution:        
    
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        n, m = len(matrix), len(matrix[0])
        direction = 0
        pos = (0,0)
        move = [(0,1),(1,0),(0,-1),(-1,0)]
        sol = []
        for _ in range(n):
            for _ in range(m):
                sol.append(matrix[pos[0]][pos[1]])
                matrix[pos[0]][pos[1]] = -1
                next_pos = pos + move[direction]
                if next_pos[0] < 0 or next_pos[1] >= m or next_pos[0] >= n or matrix[next_pos[0]][next_pos[1]] == -1:
                    direction +=1
                pos += move[direction]
                
            
            direction = (direction + 1) % 4