from typing import List

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n // 2):
            for j in range(i, n - 1 - i):
                # Save top-left
                top = matrix[i][j]
                # bottom-left -> top-left
                matrix[i][j] = matrix[-j - 1][i]
                # bottom-right -> bottom-left
                matrix[-j - 1][i] = matrix[-i - 1][-j - 1]
                # top-right -> bottom-right
                matrix[-i - 1][-j - 1] = matrix[j][-i - 1]
                # top-left -> top-right
                matrix[j][-i - 1] = top