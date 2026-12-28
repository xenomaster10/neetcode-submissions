class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        for i in range(len(matrix) // 2):
            prev = matrix[i]
            matrix[i][:]=  matrix[:][i]
            curr = matrix[:][-i -1]
            matrix[:][-i -1] = prev
            prev = matrix[-i-1][:]
            matrix[-i-1][:] = curr
            matrix[i][:] = prev


