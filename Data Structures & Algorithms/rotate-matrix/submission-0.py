class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        for i in range(len(matrix) // 2):
            prev = matrix[i]
            for j in range(4):
                curr = martrix[:][-j -1]
                martrix[:][-j -1] = prev
                curr = prev

