class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        sol = 1
        for num in nums:
            sol *= num if num != 0 else 1
        return [0 if x != 0 else sol for x in nums]