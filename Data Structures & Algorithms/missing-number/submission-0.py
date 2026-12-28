class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sol = 0
        for i in range(len(nums)):
            sol ^= i
        for num in nums:
            sol ^= num
        return sol