class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lr, rr = 0, len(matrix) - 1
        while lr <= rr:
            middle_row = (lr + rr) // 2
            lc, rc = 0 , len(matrix[0]) - 1
            while lc <= rc:
                middle_col = (lc + rc) // 2
                if matrix[middle_row][middle_col] == target:
                    return True
                elif matrix[middle_row][middle_col] < target:
                    lc = middle_col + 1
                else:
                    rc = middle_col - 1

            if matrix[middle_row][middle_col] == target:
                return True
            elif matrix[middle_row][middle_col] < target:
                lr = middle_row + 1
            else:
                rr = middle_row - 1
        return False
            


