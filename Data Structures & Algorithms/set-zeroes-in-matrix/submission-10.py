class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rc = -1
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    matrix[i][0] = 0
                    if j == 0:
                        rc = 0
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0
        if rc == 0:
            matrix[0] = [0]*len(matrix)
                
        