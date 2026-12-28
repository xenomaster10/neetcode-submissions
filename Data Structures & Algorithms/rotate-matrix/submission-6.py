class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        for i in range(len(matrix) // 2):
            for j in range(len(matrix) - 2*i):
                prev = matrix[i][j]
                matrix[i][j]=  matrix[j][i]
                curr = matrix[j][-i -1]
                matrix[j][-i -1] = prev
                prev = matrix[-i-1][j]
                matrix[-i-1][j] = curr
                matrix[i][j] = prev


