class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        sol = 1
        for num in nums:
            sol *= num 
        return [sol/x for x in nums]