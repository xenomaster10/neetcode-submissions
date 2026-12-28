class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sol = 0
        for i in range(len(nums)+1):
            sol ^= i
        for num in nums:
            sol ^= num
        return sol