class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        result = 0
        curr = 0
        for num in nums:
            if curr < 0 and  num > 0:
                curr = num
            else:
                curr += num
                result = max(result,curr)
        return result