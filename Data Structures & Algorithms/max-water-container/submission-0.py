class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left, right = 0, n - 1
        sol = 0
        while left < right:
            curr_min = min(heights[left], heights[right])
            sol = max(sol, (right-left) * curr_min)
            if curr_min == heights[left]:
                left += 1
            else:
                right -= 1
        return sol
        