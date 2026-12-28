class Solution:
    def trap(self, height: List[int]) -> int:
        sol = 0
        n = len(height)
        left, right = 0, n -1
        left_max, right_max = height[left], height[right]
        curr_min = min(left_max, right_max)

        while left < right:

            if left_max == curr_min:
                sol += max(curr_min - height[left], 0)
                left += 1
                left_max = max(height[left], left_max)
            else:
                sol += max(curr_min - height[right], 0)
                right -= 1
                right_max = max(height[right], right_max)
            curr_min = min(right_max, left_max)

        return sol
            
