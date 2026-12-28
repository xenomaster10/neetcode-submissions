class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        result = 0
        for num in nums:
            if result <= 0 and  num > 0:
                result = num
            else:
                result += num
        return result