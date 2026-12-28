class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if i-1 >= 0 and matrix[i-1][j] == 0:
                    matrix[i][j] = 0
                elif j-1 >= 0 and matrix[i][j-1] == 0:
                    matrix[i][j] = 0
                elif matrix[i][j] == 0:
                    for m in range(i):
                        matrix[m][j] = 0
                    for n in range(j):
                        matrix[i][n] = 0
        
        